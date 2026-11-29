import cadquery as cq
import numpy as np
from OCP.BRep import BRep_Tool
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeVertex
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepTools import BRepTools
from OCP.GeomLProp import GeomLProp_SLProps
from OCP.ShapeAnalysis import ShapeAnalysis_Surface
from OCP.TopAbs import TopAbs_REVERSED, TopAbs_FACE
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS
from OCP.gp import gp_Pnt

def _dist_point_to_face(p_gp: gp_Pnt, face_shape: cq.Face) -> float:
    vtx = BRepBuilderAPI_MakeVertex(p_gp).Vertex()
    ext = BRepExtrema_DistShapeShape(vtx, face_shape.wrapped)
    ext.Perform()
    if ext.IsDone() and ext.NbSolution() > 0:
        return float(ext.Value())
    return float("inf")


def shape_to_mesh_points_normals(
    shape: cq.Shape,
    linear_deflection: float = 0.5,
    angular_deflection: float = 0.3,
    max_points: int | None = 500,
    seed: int = 0,
) -> tuple[np.ndarray, np.ndarray]:
    """Tesselle un cq.Shape B-Rep et retourne (points, normals) de forme (N, 3)."""
    topo_shape = shape.wrapped
    BRepTools.Clean_s(topo_shape)
    mesh = BRepMesh_IncrementalMesh(topo_shape, linear_deflection, False, angular_deflection, True)
    mesh.Perform()

    points: list[np.ndarray] = []
    normals: list[np.ndarray] = []

    explorer = TopExp_Explorer(topo_shape, TopAbs_FACE)
    while explorer.More():
        face = TopoDS.Face_s(explorer.Current())
        location = TopLoc_Location()
        triangulation = BRep_Tool.Triangulation_s(face, location)

        if triangulation is not None:
            trsf = location.Transformation()
            reversed_face = face.Orientation() == TopAbs_REVERSED
            has_normals = triangulation.HasNormals()

            for i in range(1, triangulation.NbTriangles() + 1):
                tri = triangulation.Triangle(i)
                n1, n2, n3 = tri.Get()
                if reversed_face:
                    n2, n3 = n3, n2

                p1 = triangulation.Node(n1).Transformed(trsf)
                p2 = triangulation.Node(n2).Transformed(trsf)
                p3 = triangulation.Node(n3).Transformed(trsf)

                v1 = np.array([p1.X(), p1.Y(), p1.Z()], dtype=np.float64)
                v2 = np.array([p2.X(), p2.Y(), p2.Z()], dtype=np.float64)
                v3 = np.array([p3.X(), p3.Y(), p3.Z()], dtype=np.float64)

                # Normale du triangle (ou moyenne des normales si disponibles)
                if has_normals:
                    idx_a, idx_b, idx_c = tri.Get()
                    na = triangulation.Normal(idx_a)
                    nb = triangulation.Normal(idx_b)
                    nc = triangulation.Normal(idx_c)
                    n_vec = np.array(
                        [na.X() + nb.X() + nc.X(), na.Y() + nb.Y() + nc.Y(), na.Z() + nb.Z() + nc.Z()],
                        dtype=np.float64,
                    )
                    if reversed_face:
                        n_vec = -n_vec
                else:
                    n_vec = np.cross(v2 - v1, v3 - v1)

                n_norm = np.linalg.norm(n_vec)
                if n_norm < 1e-12:
                    continue
                n_unit = n_vec / n_norm

                centroid = (v1 + v2 + v3) / 3.0
                points.append(centroid)
                normals.append(n_unit)

        explorer.Next()

    if not points:
        return np.empty((0, 3), dtype=np.float64), np.empty((0, 3), dtype=np.float64)

    pts_arr = np.vstack(points)
    nrms_arr = np.vstack(normals)

    if max_points is not None and len(pts_arr) > max_points:
        rng = np.random.default_rng(seed)
        indices = rng.choice(len(pts_arr), size=max_points, replace=False)
        pts_arr = pts_arr[indices]
        nrms_arr = nrms_arr[indices]

    return pts_arr, nrms_arr


def _face_normal_at_point(face_shape: cq.Face, pnt: gp_Pnt) -> np.ndarray | None:
    """Retourne la normale unitaire orientée de la face B-Rep au point le plus proche de pnt."""
    topo_face = face_shape.wrapped
    surf = BRep_Tool.Surface_s(topo_face)
    if surf is None:
        return None

    # Projette le point 3D dans l'espace paramétrique (u, v) de la surface
    sas = ShapeAnalysis_Surface(surf)
    uv = sas.ValueOfUV(pnt, 1e-6)
    u, v = uv.Coord()

    props = GeomLProp_SLProps(surf, u, v, 1, 1e-6)
    if not props.IsNormalDefined():
        return None

    n = props.Normal()
    vec = np.array([n.X(), n.Y(), n.Z()], dtype=np.float64)
    norm = np.linalg.norm(vec)
    if norm < 1e-12:
        return None
    vec /= norm

    # Si la face topologique est inversée (TopAbs_REVERSED), inverser la normale
    if topo_face.Orientation() == TopAbs_REVERSED:
        vec = -vec

    return vec


def mesh_to_brep_normal_error(
    mesh_points: np.ndarray,
    mesh_normals: np.ndarray,
    target_shape: cq.Shape,
    normal_weight: float = 0.5,
) -> dict[str, float]:
    """Calcule l'erreur moyenne de projection (distance + normale) de points/normales de mesh
    vers un B-Rep CadQuery (target_shape).

    mesh_points : shape (N, 3)
    mesh_normals : shape (N, 3), supposées unitaires
    """
    faces = target_shape.Faces()
    dist_errors: list[float] = []
    normal_errors: list[float] = []

    for p, n_m in zip(mesh_points, mesh_normals):
        n_m_norm = np.linalg.norm(n_m)
        if n_m_norm < 1e-12:
            continue
        n_m_unit = n_m / n_m_norm

        p_gp = gp_Pnt(float(p[0]), float(p[1]), float(p[2]))
        vtx = BRepBuilderAPI_MakeVertex(p_gp).Vertex()

        extrema = BRepExtrema_DistShapeShape(vtx, target_shape.wrapped)
        extrema.Perform()
        if not extrema.IsDone() or extrema.NbSolution() == 0:
            continue

        dist = float(extrema.Value())
        q_gp = extrema.PointOnShape2(1)

        # Trouver la face la plus proche de q_gp pour évaluer la normale exacte
        best_face = min(faces, key=lambda f: _dist_point_to_face(q_gp, f))
        n_b = _face_normal_at_point(best_face, q_gp)
        if n_b is None:
            continue

        # 1 - |dot| vaut 0 si parallèles (même sens ou opposé), 1 si perpendiculaires
        cos_sim = float(np.clip(abs(np.dot(n_m_unit, n_b)), 0.0, 1.0))
        n_err = 1.0 - cos_sim

        dist_errors.append(dist)
        normal_errors.append(n_err)

    if not dist_errors:
        return {"mean_dist": float("inf"), "mean_normal_err": float("inf"), "score": float("inf")}

    mean_dist = float(np.mean(dist_errors))
    mean_normal_err = float(np.mean(normal_errors))
    # Normaliser la distance par la diagonale de la bounding box pour garder une échelle sans dimension
    diag = max(target_shape.BoundingBox().DiagonalLength, 1e-6)
    norm_dist = mean_dist / diag

    score = (1.0 - normal_weight) * norm_dist + normal_weight * mean_normal_err

    return {
        "mean_dist": mean_dist,
        "norm_dist": norm_dist,
        "mean_normal_err": mean_normal_err,
        "score": score,
    }

from cad_types import *
import cadquery as cq

def Workplane(inPlane: cq.Plane | PlaneStr, origin: Vector3) -> EmptyWorkplane:
    if (type(inPlane) is PlaneStr):
        inPlane = inPlane.value

    return cq.Workplane(inPlane, origin)

def workplane(workplane: FaceSelection, offset: float, invert: bool, centerOption: CenterOption) -> SketchWorkplane:
    centerOption = centerOption.value

    return workplane.workplane(offset, invert, centerOption)

def box(workplane: EmptyWorkplane, height: float, width: float, thickness: float) -> SolidWorkplane:
    return workplane.box(height, width, thickness)

def hole(workplane: SketchWorkplane | VertexSelection, diameter: float) -> SolidWorkplane:
    return workplane.hole(diameter)

def faces(workplane: SolidWorkplane, selector: cq.Selector | SelectorStr) -> FaceSelection:
    if (type(selector) is SelectorStr):
        selector = selector.value

    return workplane.faces(selector)

def rect(workplane: SketchWorkplane, xLen: float, yLen: float, centered: bool | tuple[bool, bool], forConstruction: bool) -> WireSelection:
    return workplane.rect(xLen, yLen, centered, forConstruction)

def vertices(workplane: WireSelection, selector: cq.Selector | SelectorStr) -> VertexSelection:
    if (type(selector) is SelectorStr):
        selector = selector.value

    return workplane.vertices(selector)

def cboreHole(workplane: VertexSelection, diameter: float, cboreDiameter: float, cboreDepth: float, depth: float | NoneType, clean: bool) -> SolidWorkplane:
    return workplane.cboreHole(diameter, cboreDiameter, cboreDepth, depth, clean)

def edges(workplane: SolidWorkplane, selector: cq.Selector | SelectorStr) -> EdgeSelection:
    if (type(selector) is SelectorStr):
        selector = selector.value

    return workplane.edges(selector)

def fillet(workplane: EdgeSelection, radius: float) -> SolidWorkplane:
    return workplane.fillet(radius)

def vector2(x: float, y: float) -> Vector2:
    return (x, y)

def vector3(x: float, y: float, z: float) -> Vector3:
    return (x, y, z)

def add(x: float, y: float) -> float:
    return x + y

def subtract(x: float, y: float) -> float:
    return x - y

def invert(x: float) -> float:
    return -x

def multiply(x: float, y: float) -> float:
    return x * y

def divide(x: float, y: float) -> float:
    return x / y

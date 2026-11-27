import cadquery as cq
from enum import Enum

Vector2 = tuple[float, float]
Vector3 = tuple[float, float, float]

class PlaneStr(Enum):
    XY="XY"
    YZ="YZ"
    XZ="XZ"
    front="front"
    back="back"
    top="top"
    bottom="bottom"
    left="left"
    right="right"
    Default=None

class CenterOption(Enum):
    CenterOfMass="CenterOfMass"
    ProjectedOrigin="ProjectedOrigin"
    CenterOfBoundBox="CenterOfBoundBox"

class SelectorStr(Enum):
    PlusX="+X"
    MinusX="-X"
    PlusY="+Y"
    MinusY="-Y"
    PlusZ="+Z"
    MinusZ="-Z"
    ParallelX="|X"
    ParallelY="|Y"
    ParallelZ="|Z"
    PerpendicularX="#X"
    PerpendicularY="#Y"
    PerpendicularZ="#Z"
    DirectionMinX="<X"
    DirectionMaxX=">X"
    DirectionMinY="<Y"
    DirectionMaxY=">Y"
    DirectionMinZ="<Z"
    DirectionMaxZ=">Z"
    Default=None

class EmptyWorkplane(cq.Workplane):
    pass

class SolidWorkplane(cq.Workplane):
    pass

class FaceSelection(cq.Workplane):
    pass

class WireSelection(cq.Workplane):
    pass

class VertexSelection(cq.Workplane):
    pass

class EdgeSelection(cq.Workplane):
    pass

class SketchWorkplane(cq.Workplane):
    pass

from cad_types import *
from types import NoneType

ORIGIN2: Vector2 = (0.0, 0.0)
ORIGIN3: Vector3 = (0.0, 0.0, 0.0)
T: bool = True
F: bool = False
ZERO: float = 0.0
NONE: NoneType = None

XY: PlaneStr = PlaneStr.XY
YZ: PlaneStr = PlaneStr.YZ
XZ: PlaneStr = PlaneStr.XZ
front: PlaneStr = PlaneStr.front
back: PlaneStr = PlaneStr.back
top: PlaneStr = PlaneStr.top
bottom: PlaneStr = PlaneStr.bottom
left: PlaneStr = PlaneStr.left
right: PlaneStr = PlaneStr.right
DefaultPlane: PlaneStr = PlaneStr.Default

CenterOfMass: CenterOption = CenterOption.CenterOfMass
ProjectedOrigin: CenterOption = CenterOption.ProjectedOrigin
CenterOfBoundBox: CenterOption = CenterOption.CenterOfBoundBox

PlusX: SelectorStr = SelectorStr.PlusX
MinusX: SelectorStr = SelectorStr.MinusX
PlusY: SelectorStr = SelectorStr.PlusY
MinusY: SelectorStr = SelectorStr.MinusY
PlusZ: SelectorStr = SelectorStr.PlusZ
MinusZ: SelectorStr = SelectorStr.MinusZ
ParallelX: SelectorStr = SelectorStr.ParallelX
ParallelY: SelectorStr = SelectorStr.ParallelY
ParallelZ: SelectorStr = SelectorStr.ParallelZ
PerpendicularX: SelectorStr = SelectorStr.PerpendicularX
PerpendicularY: SelectorStr = SelectorStr.PerpendicularY
PerpendicularZ: SelectorStr = SelectorStr.PerpendicularZ
DirectionMinX: SelectorStr = SelectorStr.DirectionMinX
DirectionMaxX: SelectorStr = SelectorStr.DirectionMaxX
DirectionMinY: SelectorStr = SelectorStr.DirectionMinY
DirectionMaxY: SelectorStr = SelectorStr.DirectionMaxY
DirectionMinZ: SelectorStr = SelectorStr.DirectionMinZ
DirectionMaxZ: SelectorStr = SelectorStr.DirectionMaxZ
DefaultSelector: SelectorStr = SelectorStr.Default

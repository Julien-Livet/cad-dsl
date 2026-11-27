from constants import *
from dsl import *

def test_quickstart_add_the_holes():
    height = 60.0
    width = 80.0
    thickness = 10.0
    diameter = 22.0

    Wp = Workplane(PlaneStr.XY, ORIGIN3)
    b = box(Wp, height, width, thickness)
    f1 = faces(b, SelectorStr.DirectionMaxZ)
    wp1 = workplane(f1, ZERO, F, CenterOption.CenterOfMass)
    O = hole(wp1, diameter)

    #from cadquery.vis import show
    #show(O)

def test_quickstart_more_holes():
    height = 60.0
    width = 80.0
    thickness = 10.0
    diameter = 22.0
    padding = 12.0

    Wp = Workplane(PlaneStr.XY, ORIGIN3)
    b = box(Wp, height, width, thickness)
    f1 = faces(b, SelectorStr.DirectionMaxZ)
    wp1 = workplane(f1, ZERO, F, CenterOption.CenterOfMass)
    h = hole(wp1, diameter)
    f2 = faces(h, SelectorStr.DirectionMaxZ)
    wp2 = workplane(f2, ZERO, F, CenterOption.CenterOfMass)
    r = rect(wp2, height - padding, width - padding, T, T)
    v = vertices(r, SelectorStr.Default)
    O = cboreHole(v, 2.4, 4.4, 2.1, NONE, T)

    #from cadquery.vis import show
    #show(O)

def test_quickstart_filleting():
    height = 60.0
    width = 80.0
    thickness = 10.0
    diameter = 22.0
    padding = 12.0

    Wp = Workplane(PlaneStr.XY, ORIGIN3)
    b = box(Wp, height, width, thickness)
    f1 = faces(b, SelectorStr.DirectionMaxZ)
    wp1 = workplane(f1, ZERO, F, CenterOption.CenterOfMass)
    h = hole(wp1, diameter)
    f2 = faces(h, SelectorStr.DirectionMaxZ)
    wp2 = workplane(f2, ZERO, F, CenterOption.CenterOfMass)
    r = rect(wp2, height - padding, width - padding, T, T)
    v = vertices(r, SelectorStr.Default)
    ch = cboreHole(v, 2.4, 4.4, 2.1, NONE, T)
    e = edges(ch, SelectorStr.ParallelZ)
    O = fillet(e, 10.0)

    #from cadquery.vis import show
    #show(O)

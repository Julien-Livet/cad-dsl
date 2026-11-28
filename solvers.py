from constants import *
from dsl import *

def solve_quickstart_simple_plate(parameters: dict):
    env: dict = {}

    for k, v in parameters.items():
        env.update({k: eval(str(v), globals())})

    globals().update(env)

    Wp = Workplane(XY, ORIGIN3)
    O = box(Wp, height, width, thickness)

    for k in env:
        globals().pop(k, None)

    return O

def solve_quickstart_add_the_holes(parameters: dict):
    env: dict = {}

    for k, v in parameters.items():
        env.update({k: eval(str(v), globals())})

    globals().update(env)

    Wp = Workplane(XY, ORIGIN3)
    b = box(Wp, height, width, thickness)
    f1 = faces(b, DirectionMaxZ)
    wp1 = workplane(f1, ZERO, F, CenterOfMass)
    O = hole(wp1, diameter)

    for k in env:
        globals().pop(k, None)

    return O

def solve_quickstart_more_holes(parameters: dict):
    env: dict = {}

    for k, v in parameters.items():
        env.update({k: eval(str(v), globals())})

    globals().update(env)

    Wp = Workplane(XY, ORIGIN3)
    b = box(Wp, height, width, thickness)
    f1 = faces(b, DirectionMaxZ)
    wp1 = workplane(f1, ZERO, F, CenterOfMass)
    h = hole(wp1, diameter)
    f2 = faces(h, DirectionMaxZ)
    wp2 = workplane(f2, ZERO, F, CenterOfMass)
    r = rect(wp2, subtract(height, padding), subtract(width, padding), T, T)
    v = vertices(r, DefaultSelector)
    O = cboreHole(v, cboreHole_diameter, cboreHole_cboreDiameter, cboreHole_cboreDepth, NONE, T)

    for k in env:
        globals().pop(k, None)

    return O

def solve_quickstart_filleting(parameters: dict):
    env: dict = {}

    for k, v in parameters.items():
        env.update({k: eval(str(v), globals())})

    globals().update(env)

    Wp = Workplane(XY, ORIGIN3)
    b = box(Wp, height, width, thickness)
    f1 = faces(b, DirectionMaxZ)
    wp1 = workplane(f1, ZERO, F, CenterOfMass)
    h = hole(wp1, diameter)
    f2 = faces(h, DirectionMaxZ)
    wp2 = workplane(f2, ZERO, F, CenterOfMass)
    r = rect(wp2, subtract(height, padding), subtract(width, padding), T, T)
    v = vertices(r, DefaultSelector)
    ch = cboreHole(v, cboreHole_diameter, cboreHole_cboreDiameter, cboreHole_cboreDepth, NONE, T)
    e = edges(ch, ParallelZ)
    O = fillet(e, p_fillet)

    for k in env:
        globals().pop(k, None)

    return O

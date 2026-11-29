import json
from solvers import *
import utils

def checkData(fun, data: dict):
    for d in data:
        parameters = d["parameters"]
        output = d["output"]
        env: dict = {}

        for k, v in parameters.items():
            env.update({k: eval(str(v), globals())})

        globals().update(env)
        output = eval(output, globals())

        for k in env:
            globals().pop(k, None)

        O = fun(parameters)

        pts, nrms = utils.shape_to_mesh_points_normals(
            output.val(),
            linear_deflection=0.5,
            angular_deflection=0.3,
            max_points=400,
        )

        metrics = utils.mesh_to_brep_normal_error(pts, nrms, O.val(), normal_weight=0.5)

        assert(metrics["mean_dist"] < 0.1)

def test_quickstart_simple_plate():
    with open("data/training/quickstart_simple_plate.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    trainData = data["train"]
    testData = data["test"]

    checkData(solve_quickstart_simple_plate, trainData)
    checkData(solve_quickstart_simple_plate, testData)

def test_quickstart_add_the_holes():
    with open("data/training/quickstart_add_the_holes.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    trainData = data["train"]
    testData = data["test"]

    checkData(solve_quickstart_add_the_holes, trainData)
    checkData(solve_quickstart_add_the_holes, testData)

def test_quickstart_more_holes():
    with open("data/training/quickstart_more_holes.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    trainData = data["train"]
    #testData = data["test"]

    checkData(solve_quickstart_more_holes, trainData)
    #checkData(solve_quickstart_more_holes, testData)

def test_quickstart_filleting():
    with open("data/training/quickstart_filleting.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    trainData = data["train"]
    #testData = data["test"]

    checkData(solve_quickstart_filleting, trainData)
    #checkData(solve_quickstart_filleting, testData)

import json


def loadConfig(path):
    with open(path) as f:
        return json.load(f)

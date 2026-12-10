import json
import time
import os
from utils import *

def verifier():
    file = chemin("sauvegarde.json")
    if not os.path.exists(file):
        return False

    with open(file, "r", encoding="utf-8") as f:
        if f.read().strip() == "":
            return False

    with open(file, "r", encoding="utf-8") as f:
        value = json.load(f)

    for key in ["detective", "contexte", "verite"]:
        if key not in value or value[key] is None:
            return False

    return True

def charger():
    with open(chemin("sauvegarde.json"), "r", encoding="utf-8") as f:
        value = json.load(f)
        data = tuple(value.values())

    return (value["detective"], value["contexte"], value["verite"])

def sauvegarder(detective,contexte,verite):
    data = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": time.strftime("%d/%m/%Y %H:%M:%S")
    }

    with open(chemin("sauvegarde.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def effacer():
    data = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }

    with open(chemin("sauvegarde.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
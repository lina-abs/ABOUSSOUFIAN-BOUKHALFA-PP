import json

def chemin(nom):
    return "data/" + nom

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding ="utf-8") as f:
        return json.load(f)


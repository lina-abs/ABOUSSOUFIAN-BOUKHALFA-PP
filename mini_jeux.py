from utils import charger_fichier

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")

    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme

    return {}



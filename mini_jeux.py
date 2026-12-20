from utils import charger_fichier

def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")

    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme

    return {}


def _normaliser(texte):
    texte = texte.strip()
    texte = texte.lower()

    accents = "àâäéèêëîïôöùûüçÿ"
    lettres = "aaaeeeeiioouuucy"

    for i in range(len(accents)):
        texte = texte.replace(accents[i], lettres[i])
    return texte
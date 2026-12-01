from utils import charger_fichier

def _lire_personnages(nom_fichier):
    personnages = charger_fichier(nom_fichier)
    L = []

    for p in personnages:
        L.append((p["code"], p["nom"], p["role"]))

    return tuple(L)

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}

for p in VISITEURS:
    CODES[p[0]] = p[1]

for p in EMPLOYES:
    CODES[p[0]] = p[1]



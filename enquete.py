from personnages import VISITEURS, EMPLOYES
import random
from utils import charger_fichier

def trouver_personne(code):
    for p in VISITEURS:
        if p[0] == code:
            return("visiteur", p[1], p[2])

    for p in EMPLOYES:
        if p[0] == code:
            return("employe", p[1], p[2])


    return(None, None, None)


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)

    temoignages = charger_fichier("temoignages.json")
    fiche = None
    for t in temoignages:
        if t["code"] == code:
            fiche = t

    implique = False
    if code == verite["coupable_principal"] or code == verite["complice"]:
        implique = True

    if implique:
        phrase = random.choice(fiche["coupable"])
    else:
        phrase = random.choice(fiche["innocent"])

    nerveux = implique
    if random.randint(1, 10) <= 3:
        nerveux = not nerveux

    print("Vous interrogez " + nom + ", " + role + " (présent(e) hier soir).")
    print(" " + nom + " déclare : « " + phrase + " »")
    if nerveux:
        print(" (Micro attitude : le témoin semble nerveux et hésite.)")
    else:
        print(" (Micro attitude : le témoin est calme et répond avec précision.)")

    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] = detective["score"] + 5

    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
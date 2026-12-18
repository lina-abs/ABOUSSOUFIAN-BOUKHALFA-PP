import random
from personnages import VISITEURS
from personnages import EMPLOYES
from utils import charger_fichier
from utils import ecrire_json
from utils import noter_au_journal

def debuter_enquete(detective):
    print(detective)

def entrer():
    input("Appuyez sur Entrée pour continuer")

def _generer_partie():
    types = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]
    type_affaire = random.choice(types)
    if type_affaire == "faux_vol":
        coupable_principal = None
    else:
        coupable_principal = random.choice(VISITEURS)[0]
    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    else:
        complice = None
    if type_affaire == "mise_en_scene":
        innocent = random.choice(VISITEURS)[0]
        while innocent == coupable_principal:
            innocent = random.choice(VISITEURS)[0]
    else:
        innocent = None

    scores_de_base = {}

    for p in VISITEURS:
        scores_de_base[p[0]] = random.randint(5,30)

    for p in EMPLOYES:
        scores_de_base[p[0]] = random.randint(5, 30)

    objets = charger_fichier("objets_voles.json")
    vol_au_depart = 0

    for objet in objets:
        vol_au_depart = vol_au_depart + objet["valeur_estimee"]

    verite = {
    "coupable_principal" : coupable_principal,
    "complice" : complice,
    "type_affaire" : type_affaire,
    "innocente" : innocent,
    "vol_au_depart" : vol_au_depart,
    "scores_de_base" : scores_de_base
    }

    ecrire_json(verite, "verite_partie.json")
    return verite

def _chapitre1(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("==============================================================", "\n")
    print()

    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.", "\n", "Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.", "\n")
    print("« Détective", detective["nom"], "il faut venir immédiatement ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu »", "\n")
    print()

    print("Liste des pièces disparues :")

    objets = charger_fichier("objets_voles.json")
    for objet in objets:
        print("•", objet["id"], "-", objet["nom"], "-", "vitrine", objet["vitrine"], objet["emplacement"], "-", objet["valeur_estimee"], "€")

    print("Valeur totale estimée :", verite["vol_au_depart"], "€")
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence.", "\n")

    noter_au_journal("Découverte du vol des quatre bijoux")
    entrer()
    detective["chapitre"] = 2



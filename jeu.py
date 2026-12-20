import random
from personnages import VISITEURS
from personnages import EMPLOYES
from utils import charger_fichier
from utils import ecrire_json
from utils import noter_au_journal
from sauvegarde import verifier
from sauvegarde import charger
from sauvegarde import sauvegarder
from sauvegarde import effacer
from mini_jeux import enigme_logique
from indices import choisir_indices
from personnages import CODES
from enquete import interroger
from mini_jeux import mots_cles
import time
import random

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

def _afficher_etat(detective, verite):
   print(f"---Etat de l'enquête - Chapitre{detective['chapitre']}---")
   print(f"Score du détective : {detective['score']}")

   noms = []
   for code in detective["suspects_identifies"]:
      noms.append(CODES[code])
   print(f"Suspects identifiés ({len(noms)}/{len(VISITEURS)}) : {', '.join(noms)}")

   if verite["type_affaire"] == "faux_vol":
     total_indices = 4
   elif verite["type_affaire"] == "mise_en_scene":
     total_indices = 8
   else:
      total_indices = 7
   indices = detective["indices_trouves"]
   print(f"Indices trouvés ({len(indices)}/{total_indices}) : {','.join(indices)}")


def _relever_indice(detective, code, verite):
    disponibles = choisir_indices(verite["type_affaire"])
    if code in disponibles and code not in detective["indices_trouves"]:
       detective["indices_trouves"].append(code)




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



def _chapitre2(detective, contexte, verite):
    print("=" * 62)
    print("CHAPITRE 2 - INSPECTION DE LA SCENE")
    print("=" * 62)

    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    time.sleep(2)

    _relever_indice(detective, "I01", verite)
    print("[+ Indice I01 ajouté à votre dossier]")
    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    time.sleep(2)

    print(
        "Le directeur vous confie les accès : « Ouvrez la salle des caméras pour consulter les enregistrements de la nuit.  » ")

    reussi = enigme_logique(detective)
    if reussi == True:
        print("La porte de la salle des caméras s'ouvre avec le code.")
    else:
        print("La porte cède. Vous accédez quand même aux enregistrements.")
    print(
        "La salle des caméras est ouverte. Les images sont copiées ; leur analyse demandera quelques heures (elle sera disponible au chapitre 4).")

    noter_au_journal("Chapitre 2 : inspection de la scène, indice I01 relevé.")
    detective["chapitre"] = 3
    entrer()



def debuter_enquete(detective):
 reprise = False

 if verifier():
    choix = input("Une enquête est en cours, souhaitez-vous la reprendre ? (Oui/Non):").strip().lower()
    while choix != "oui" and choix != "non":
        print("Répondez par oui ou non.")
        choix = input("Une enquête est en cours, souhaitez-vous la reprendre ?:").strip().lower()
    if choix == "oui":
        detective, contexte, verite = charger()
        print(f"Reprise de l'enquête du detective {detective['nom']}.")
        _afficher_etat(detective, verite)
        reprise = True

 if not reprise:
    verite = _generer_partie()
    contexte = {"interroges":[]}

 if detective["chapitre"] == 1:
       _chapitre1(detective, contexte, verite)
       sauvegarder(detective, contexte, verite)
 if detective["chapitre"] == 2:
       _chapitre2(detective, contexte, verite)
       sauvegarder(detective, contexte, verite)
 if detective["chapitre"] == 3:
       _chapitre3(detective, contexte, verite)
       sauvegarder(detective, contexte, verite)
 if detective["chapitre"] == 4:
       _chapitre4(detective, contexte, verite)
       sauvegarder(detective, contexte, verite)
 if detective["chapitre"] == 5:
       _chapitre5(detective, contexte, verite)
       sauvegarder(detective, contexte, verite)
 if detective["chapitre"] == 6:
       _chapitre6(detective, contexte, verite)
       effacer()

def _chapitre3(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("==============================================================")
    print()

    print("Sept visiteurs étaient présents au musée durant la nuit :")

    for p in VISITEURS:
        print(p[0], "-", p[1], "(", p[2], ")")

    print()
    print("Cinq employés étaient de service :")

    for p in EMPLOYES:
        print(p[0], "—", p[1], "(", p[2], ")")

    print()
    print("Interrogez les personnes une à une.")
    print("Tapez un code, 'aide' pour rappeler la liste ou 'suite' pour continuer.")

    code = ""

    while code != "SUITE":
        code = input("Code : ").strip().upper()
        if code == "AIDE":
            print("Visiteurs : V01 à V07. Employés : E01 à E05.")
        elif code in CODES:
            interroger(detective, code, verite, contexte)
        elif code != "SUITE":
            print("Code invalide. Veuillez réessayer")

    print()
    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")

    _relever_indice(detective, "I03", verite)

    if mots_cles(detective) == True:
        _relever_indice(detective,"I04", verite)
    else:
        print("Le registre reste inexploitable.")
    _relever_indice(detective, "I05", verite)

    noter_au_journal("Chapitre 3 : interrogatoires terminés et registre examiné.")
    entrer()
    detective["chapitre"] = 4
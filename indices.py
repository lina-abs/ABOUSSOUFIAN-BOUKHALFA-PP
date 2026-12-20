from utils import charger_fichier, trier
from personnages import VISITEURS, CODES



def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        indices = ["I01", "I07", "I09", "I10"]
    else:
        indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")

    return indices


def _cibles(role, verite):
  implique = []
  innocente = []
  coupable = verite["coupable_principal"]
  complice = verite["complice"]
  piege = verite["innocente"]

  if role == "contournement_alarme" or role == "temoignage_contradictoire":
    if complice is not None:
        implique.append(complice)
    elif coupable is not None:
        implique.append(coupable)

  elif role == "empreinte_gants" or role == "chronologie_trou":
    if coupable is not None:
        implique.append(coupable)

  elif role == "extrait_camera":
    if verite["type_affaire"] == "mise_en_scene":
       if piege is not None:
        implique.append(piege)
    elif coupable is not None:
        implique.append(coupable)

  elif role == "mise_en_scene":
        if piege is not None:
            implique.append(piege)

  elif role == "alibi_solide":
    for v in VISITEURS:
        if v[0] != coupable and v[0] != piege:
            innocente.append(v[0])

  elif role == "faux_vol":
    for v in VISITEURS:
        innocente.append(v[0])

  return implique, innocente


def cartes_trouvees(detective, verite):
        indices = charger_fichier("indices.json")
        cartes = []


        for indice in indices:
            if indice["id"] in detective["indices_trouves"]:
                implique, innocente = _cibles(indice["role"], verite)
                indice["implique"] = implique
                indice["innocente"] = innocente
                cartes.append(indice)

        return cartes


def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]

    cartes = cartes_trouvees(detective, verite)
    for carte in cartes:
        for code in carte["implique"]:
            scores[code] = scores[code] + 15
            if scores[code] > 100:
                scores[code] = 100
        for code in carte["innocente"]:
            scores[code] = scores[code] - 20
            if scores[code] < 0:
                scores[code] = 0

    hypotheses = []
    for code in scores:
        nom = CODES[code]
        if scores[code] >= 70:
            hypotheses.append(nom + " : est très suspect, concentrez vos recherches.")
        elif scores[code] >= 45:
            hypotheses.append(nom + " : est suspect, interrogez lui en priorité.")
        elif scores[code] <= 10:
            hypotheses.append(nom + " : est quasiment innocenté.")

    detective["hypotheses"] = hypotheses
    return scores


def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)

    print("=== CARTES D'INDICES DÉCOUVERTES ===")

    for carte in cartes:
        print(carte)
        print()



def afficher_scores(scores):
  classement = trier(scores)
  print("--- Voici les scores de suspicion (sur 100) ---")

  premier = classement[0]
  print(" " + CODES[premier[0]] + " " + str(premier[1]) + " 1")

  for i in range(1, len(classement)):
      couple = classement[i]
      code = couple[0]
      score = couple[1]
      print(" " + CODES[code] + " " + str(score))


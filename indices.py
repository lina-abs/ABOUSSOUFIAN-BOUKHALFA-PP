from utils import charger_fichier


def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        indices = ["I01", "I07", "I09", "I10"]
    else:
        indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")

    return indices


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

def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)

    print("=== CARTES D'INDICES DÉCOUVERTES ===")

    for carte in cartes:
        print(carte)
        print()



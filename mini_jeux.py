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


def enigme_logique(detective):
  enigme = _charger_enigme("E01")
  print("--- ENIGME LOGIQUE ---")
  print(enigme["question"])

  for essai in range(3):
    code = input("Code (3 chiffres) : ").strip()
    if code == enigme["reponse"]:
        detective["score"] = detective["score"] + 10
        print("Bien vu ! Le voyant passe au vert.")
        return True
    restantes = 2 - essai
    if restantes > 0:
        print("Code refusé (" + str(restantes) + " tentative(s) restante(s)). Indices : " + enigme["indice"])

  detective["score"] = detective["score"] - 10
  print("Code refusé, forcez la porte avec un pied-de-biche.")
  return False


def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print("---RECHERCHE DE MOTS CLES---")
    print("Contenu du registre (clé USB trouvée dans le bureau de la sécurité) :")
    print("« " + enigme["texte"] + " »")
    print("Quel mot clé revient le plus souvent dans ce registre ?")

    for essai in range(3):
        mot = input("Mot clé : ")
        if _normaliser(mot) == _normaliser(enigme["reponse"]):
            detective["score"] = detective["score"] + 10
            print("Exact, ce détail confirme plusieurs présences.")
            return True
        detective["score"] = detective["score"] - 2
        print("Ce n'est pas le bon mot clé (-2 points). Indice : " + enigme["indice"])

    print("Le mot clé était : " + enigme["reponse"])
    return False

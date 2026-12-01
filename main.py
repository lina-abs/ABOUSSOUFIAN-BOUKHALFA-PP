import time

from jeu import debuter_enquete



def titre():
    print("Le mystère du Louvre, vous allez devoir résoudre une enquête concernant 4 bijoux volés dans l'enceinte du musée." + "\n")
    time.sleep(2)
    print("Que le jeu commence !" + "\n")
    time.sleep(2)
    print("C'est parti !" + "\n")

def main():
    name = input("Quel est votre nom Detective:").strip()
    while name == "":
         print ("Le nom ne peut pas être vide")
         name = input("Quel est votre nom Détective:").strip()

    detective = {
    "nom": name,
    "chapitre": 1,
    "score": 0,
    "suspects_identifies": [],
    "indices_trouves": []
    }

    titre()
    time.sleep(2)
    print(f"Détective {name}, l'enquête commence !")
    time.sleep(1)
    debuter_enquete(detective)

main()



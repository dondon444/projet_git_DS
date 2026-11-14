
# Application de gestion des tâches

taches = []

def afficher_menu():
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("0. Quitter")


def main():
    choix = ""

    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "0":
            print("Au revoir !")
        else:
            print("Choix invalide, veuillez réessayer.")


main()

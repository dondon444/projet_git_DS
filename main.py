
# Application de gestion des tâches

taches = []


def afficher_menu():
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Ajouter une tâche : ").strip()

    if titre == "":
        print("Erreur : le titre de la tâche ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche à afficher.")
    else:
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")


def rechercher_tache():
    mot_cle = input("Mot-clé à rechercher : ").strip()

    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
    else:
        trouve = False

        for i in range(len(taches)):
            if mot_cle.lower() in taches[i].lower():
                print(f"{i + 1}. {taches[i]}")
                trouve = True

        if trouve == False:
            print("Recherche infructueuse : aucune tâche ne correspond au mot-clé.")


def main():
    choix = ""

    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Choix invalide, veuillez réessayer.")


main()

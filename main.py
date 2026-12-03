# Application de gestion des tâches

taches = []


def afficher_menu():
    print()
    print("=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Ajouter une tâche : ").strip()

    if titre == "":
        print("Erreur : le titre de la tâche ne peut pas être vide.")
    else:
        taches.append({"titre": titre, "terminee": False})
        print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche à afficher.")
    else:
        for i in range(len(taches)):
            if taches[i]["terminee"] == True:
                etat = "Terminée"
            else:
                etat = "À faire"

            print(f"{i + 1}. {taches[i]['titre']} - {etat}")


def rechercher_tache():
    mot_cle = input("Mot-clé à rechercher : ").strip()

    if mot_cle == "":
        print("Erreur : le mot-clé ne peut pas être vide.")
    else:
        trouve = False

        for i in range(len(taches)):
            if mot_cle.lower() in taches[i]["titre"].lower():
                print(f"{i + 1}. {taches[i]['titre']}")
                trouve = True

        if trouve == False:
            print("Recherche infructueuse : aucune tâche ne correspond au mot-clé")


def modifier_tache():
    numero = input("Numéro de la tâche à modifier : ").strip()

    if numero.isdigit():
        numero = int(numero)

        if numero >= 1 and numero <= len(taches):
            nouveau_titre = input("Nouveau titre : ").strip()

            if nouveau_titre == "":
                print("Erreur : le titre ne peut pas être vide.")
            else:
                taches[numero - 1]["titre"] = nouveau_titre
                print("Tâche modifiée avec succès.")
        else:
            print("Numéro de tâche invalide.")
    else:
        print("Veuillez saisir un numéro valide.")


def supprimer_tache():
    numero = input("Numéro de la tâche à supprimer : ").strip()

    if numero.isdigit():
        numero = int(numero)

        if numero >= 1 and numero <= len(taches):
            confirmation = input("Confirmer la suppression ? (oui/non) ")

            if confirmation.lower() == "oui":
                taches.pop(numero - 1)
                print("Tâche supprimée avec succès.")
            else:
                print("Suppression annulée.")
        else:
            print("Numéro de tâche invalide.")
    else:
        print("Veuillez saisir un numéro valide.")


def terminer_tache():
    numero = input("Numéro de la tâche à terminer : ").strip()

    if numero.isdigit():
        numero = int(numero)

        if numero >= 1 and numero <= len(taches):
            taches[numero - 1]["terminee"] = True
            print("Tâche marquée comme terminée.")
        else:
            print("Numéro de tâche invalide.")
    else:
        print("Veuillez saisir un numéro valide.")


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
        elif choix == "4":
            modifier_tache()
        elif choix == "5":
            supprimer_tache()
        elif choix == "6":
            terminer_tache()
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Choix invalide, veuillez réessayer.")


main()

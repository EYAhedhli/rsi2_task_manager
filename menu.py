from client import ClientTaches

def menu():
    cli = ClientTaches()

    while True:
        print("\n--- MENU ---")
        print("1. Ajouter tâche")
        print("2. Lister tâches")
        print("3. Supprimer tâche")
        print("4. Changer statut")
        print("0. Quitter")

        choix = input("Choix : ")

        if choix == "1":
            titre = input("Titre : ")
            desc = input("Description : ")
            rep = cli.envoyer({"action": "add", "titre": titre, "description": desc})
            print(rep)

        elif choix == "2":
            rep = cli.envoyer({"action": "list"})
            for t in rep["taches"]:
                print(f"{t['id']} - {t['titre']} ({t['statut']})")

        elif choix == "3":
            idt = int(input("ID à supprimer : "))
            print(cli.envoyer({"action": "del", "id": idt}))

        elif choix == "4":
            idt = int(input("ID : "))
            statut = input("Nouveau statut (TODO/DOING/DONE) : ")
            print(cli.envoyer({"action": "status", "id": idt, "statut": statut}))

        elif choix == "0":
            break

        else:
            print("Choix invalide")


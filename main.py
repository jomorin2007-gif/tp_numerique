taches = []


def ajouter_tache(titre):
    taches.append({"titre": titre, "fait": False})


def afficher_taches():
    for i, tache in enumerate(taches, start=1):
        etat = "OK" if tache["fait"] else "A FAIRE"
        print(f"{i}. [{etat}] {tache['titre']}")

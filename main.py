taches = []


def ajouter_tache(titre):
    taches.append({"titre": titre, "fait": False})


def marquer_fait(index):
    if 1 <= index <= len(taches):
        taches[index - 1]["fait"] = True


def afficher_taches():
    for i, tache in enumerate(taches, start=1):
        etat = "OK" if tache["fait"] else "A FAIRE"
        print(f"{i}. [{etat}] {tache['titre']}")


if __name__ == "__main__":
    ajouter_tache("Finir le TP CN3")
    ajouter_tache("Faire la capture d'écran")
    marquer_fait(1)
    afficher_taches()

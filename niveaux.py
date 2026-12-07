
def charger_niveau(nom_fichier):
    # Ouvre un fichier texte de niveau et renvoie une grille (liste de listes).
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        lignes = fichier.readlines()

        grille = []
        for ligne in lignes:
            # On enlève le saut de la ligne invisible à la fin.
            ligne_propre = ligne.strip("\n")
            # On transforme chaque caractère en éléments d'une liste.
            grille.append(list(ligne_propre))

    # Le "return" est sorti de la boucle pour renvoyer TOUTE la grille à la fin !
    return grille

if __name__ == "__main__":
    # Ne pas oublier les guillemets autour du nom du fichier !
    mon_niveau = charger_niveau("niveau1.txt")
    print("Voici la grille chargée :")
    print(mon_niveau)
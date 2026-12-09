from niveaux import charger_niveau, find_cases
from gameplay import deplacer_joueur


def afficher_grille(grid):
    for line in grid:
        print("".join(line))
    print("-" * 20)


grid = charger_niveau("niveau1.txt")
positions_joueur = find_cases(grid, "@")
r, c = positions_joueur[0]

print("Départ : ",r, c)
afficher_grille(grid)

r, c = deplacer_joueur(grid, r, c, "droite")
print("Après droite : ",r, c)
afficher_grille(grid)
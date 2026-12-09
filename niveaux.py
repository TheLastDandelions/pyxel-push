def charger_niveau(nom_fichier):
    with open(nom_fichier, "r", encoding="utf-8") as f:
        texte = f.read()
    
    lines = texte.split("\n")
    
    grid = []
    for line in lines:
        grid.append(list(line))
        
    return grid


def find_cases(grid, value):
    positions = []
    for r in range (len(grid)):
        for c in range (len(grid[r])):
            if grid[r][c] == value:
                positions.append([r, c])
    return positions

if __name__ == "__main__":
    niveaux = ["niveau1.txt", "niveau2.txt", "niveau3.txt"]
    for nom in niveaux:
            grid = charger_niveau(nom)
            print(nom, len(grid), len(grid[0]))
    mon_niveau = charger_niveau("niveau1.txt")
    
    print(mon_niveau)
    print(find_cases(mon_niveau, "$"))
    print(find_cases(mon_niveau, "@"))
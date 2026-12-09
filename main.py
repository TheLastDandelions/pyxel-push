import pyxel
from niveaux import charger_niveau, find_cases
from gameplay import deplacer_joueur

TILE = 16


def est_victoire(grid, targets):
    if not targets:
        return False
    return all(grid[tr][tc] == "$" for tr, tc in targets)


def reset_level():
    grid = charger_niveau("niveau3.txt")
    targets = {tuple(pos) for pos in find_cases(grid, ".")}

    for tr, tc in targets:
        grid[tr][tc] = " "

    r, c = find_cases(grid, "@")[0]

    state["grid"] = grid
    state["targets"] = targets
    state["r"] = r
    state["c"] = c
    state["victoire"] = False


grid = charger_niveau("niveau3.txt")
targets = {tuple(pos) for pos in find_cases(grid, ".")}

for tr, tc in targets:
    grid[tr][tc] = " "

r, c = find_cases(grid, "@")[0]

state = {
    "grid": grid,
    "targets": targets,
    "r": r,
    "c": c,
    "victoire": False,
}


def update():
    if pyxel.btnp(pyxel.KEY_R):
        reset_level()
        return

    if state["victoire"]:
        return

    direction = None
    if pyxel.btnp(pyxel.KEY_UP):
        direction = "haut"
    elif pyxel.btnp(pyxel.KEY_DOWN):
        direction = "bas"
    elif pyxel.btnp(pyxel.KEY_LEFT):
        direction = "gauche"
    elif pyxel.btnp(pyxel.KEY_RIGHT):
        direction = "droite"

    if direction is not None:
        state["r"], state["c"] = deplacer_joueur(
            state["grid"],
            state["r"],
            state["c"],
            direction,
        )
        state["victoire"] = est_victoire(state["grid"], state["targets"])


def draw():
    pyxel.cls(0)
    grid = state["grid"]
    targets = state["targets"]

    # 1. Murs et caisses (couleur changée si posée sur une cible)
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            case = grid[r][c]
            x = c * TILE
            y = r * TILE

            if case == "#":
                pyxel.rect(x, y, TILE, TILE, 5)
            elif case == "$":
                couleur_caisse = 11 if (r, c) in targets else 9
                pyxel.rect(x + 2, y + 2, TILE - 4, TILE - 4, couleur_caisse)

    # 2. Cibles visibles (petit repère si une caisse est déjà dessus)
    for tr, tc in targets:
        cx = tc * TILE + TILE // 2
        cy = tr * TILE + TILE // 2
        rayon = 2 if grid[tr][tc] == "$" else 4
        pyxel.circ(cx, cy, rayon, 10)

    # 3. Joueur au-dessus
    px = state["c"] * TILE + TILE // 2
    py = state["r"] * TILE + TILE // 2
    pyxel.circ(px, py, TILE // 2 - 2, 11)

    # 4. Rappel touche R et message de victoire
    pyxel.text(4, 4, "R: Reset", 7)

    if state["victoire"]:
        msg = "VICTOIRE !"
        tx = (largeur - len(msg) * 4) // 2
        ty = hauteur // 2 - 3
        pyxel.rect(tx - 4, ty - 3, len(msg) * 4 + 8, 11, 1)
        pyxel.text(tx, ty, msg, 10)


hauteur = len(state["grid"]) * TILE
largeur = len(state["grid"][0]) * TILE

pyxel.init(largeur, hauteur, title="Sokoban")
pyxel.run(update, draw)
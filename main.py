import pyxel
from niveaux import charger_niveau, find_cases
from gameplay import deplacer_joueur

TILE = 16
HUD = 20
MARGE = 4
NIVEAUX = ["niveau1.txt", "niveau2.txt", "niveau3.txt"]
DIRS = {
    pyxel.KEY_UP: "haut",
    pyxel.KEY_DOWN: "bas",
    pyxel.KEY_LEFT: "gauche",
    pyxel.KEY_RIGHT: "droite",
}


def est_victoire(grid, targets):
    return bool(targets) and all(grid[tr][tc] == "$" for tr, tc in targets)


def dimensions_niveau(grid):
    return max(len(ligne) for ligne in grid) * TILE, len(grid) * TILE


def taille_fenetre_max(niveaux):
    max_l, max_h = 0, 0
    for nom in niveaux:
        l, h = dimensions_niveau(charger_niveau(nom))
        max_l = max(max_l, l)
        max_h = max(max_h, h)
    return max_l + 2 * MARGE, max_h + HUD + 2 * MARGE


def charger_etat(niveau_idx):
    grid = charger_niveau(NIVEAUX[niveau_idx])
    targets = {tuple(pos) for pos in find_cases(grid, ".")}
    for tr, tc in targets:
        grid[tr][tc] = " "
    r, c = find_cases(grid, "@")[0]
    largeur, hauteur = dimensions_niveau(grid)

    state.update({
        "niveau_idx": niveau_idx,
        "grid": grid,
        "targets": targets,
        "r": r,
        "c": c,
        "coups": 0,
        "victoire": False,
        "termine": False,
        "largeur": largeur,
        "hauteur": hauteur,
    })


state = {}
charger_etat(0)


def update():
    if pyxel.btnp(pyxel.KEY_R):
        charger_etat(state["niveau_idx"])
        return

    if state["termine"]:
        return

    if state["victoire"]:
        if pyxel.btnp(pyxel.KEY_SPACE):
            if state["niveau_idx"] + 1 < len(NIVEAUX):
                charger_etat(state["niveau_idx"] + 1)
            else:
                state["termine"] = True
        return

    for touche, direction in DIRS.items():
        if pyxel.btnp(touche):
            ancien_r, ancien_c = state["r"], state["c"]
            state["r"], state["c"] = deplacer_joueur(
                state["grid"], ancien_r, ancien_c, direction
            )
            if (state["r"], state["c"]) != (ancien_r, ancien_c):
                state["coups"] += 1
            state["victoire"] = est_victoire(state["grid"], state["targets"])
            break


def draw_mur(x, y):
    pyxel.rect(x, y, TILE, TILE, 1)
    pyxel.rect(x + 1, y + 1, TILE - 2, TILE - 2, 5)
    pyxel.line(x + 1, y + 1, x + TILE - 2, y + 1, 12)
    pyxel.line(x + 1, y + 1, x + 1, y + TILE - 2, 12)
    pyxel.rectb(x, y, TILE, TILE, 0)


def draw_sol(x, y):
    pyxel.rect(x, y, TILE, TILE, 1)
    pyxel.rectb(x, y, TILE, TILE, 0)


def draw_cible(x, y, caisse_dessus):
    cx = x + TILE // 2
    cy = y + TILE // 2
    pyxel.circb(cx, cy, 5, 10)
    if not caisse_dessus:
        pyxel.circ(cx, cy, 2, 10)


def draw_caisse(x, y, sur_cible):
    couleur_fond = 11 if sur_cible else 9
    couleur_bord = 3 if sur_cible else 4
    pyxel.rect(x + 2, y + 2, TILE - 4, TILE - 4, couleur_fond)
    pyxel.rectb(x + 2, y + 2, TILE - 4, TILE - 4, couleur_bord)
    pyxel.rect(x + 6, y + 6, 4, 4, 7)


def draw_joueur(x, y):
    cx = x + TILE // 2
    cy = y + TILE // 2
    pyxel.circ(cx, cy, 6, 8)
    pyxel.circb(cx, cy, 6, 7)
    pyxel.pset(cx - 2, cy - 1, 7)
    pyxel.pset(cx + 2, cy - 1, 7)


def draw():
    pyxel.cls(0)
    grid = state["grid"]
    targets = state["targets"]

    offset_x = (pyxel.width - state["largeur"]) // 2
    offset_y = HUD + (pyxel.height - HUD - state["hauteur"]) // 2

    # 1. Sol et murs
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            x = offset_x + c * TILE
            y = offset_y + r * TILE
            if grid[r][c] == "#":
                draw_mur(x, y)
            else:
                draw_sol(x, y)

    # 2. Cibles
    for tr, tc in targets:
        x = offset_x + tc * TILE
        y = offset_y + tr * TILE
        draw_cible(x, y, grid[tr][tc] == "$")

    # 3. Caisses
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "$":
                x = offset_x + c * TILE
                y = offset_y + r * TILE
                draw_caisse(x, y, (r, c) in targets)

    # 4. Joueur
    px = offset_x + state["c"] * TILE
    py = offset_y + state["r"] * TILE
    draw_joueur(px, py)

    # 5. Barre d'infos en haut
    pyxel.rect(0, 0, pyxel.width, 17, 1)
    pyxel.line(0, 17, pyxel.width, 17, 5)
    pyxel.text(4, 3, f"Coups:{state['coups']} | R:Reset", 7)
    pyxel.text(4, 10, f"ESPACE:Suivant | Niv:{state['niveau_idx'] + 1}/{len(NIVEAUX)}", 7)

    # 6. Banniere victoire / fin
    msg = "BRAVO !" if state["termine"] else ("VICTOIRE !" if state["victoire"] else "")
    if msg:
        box_w = len(msg) * 4 + 14
        box_h = 15
        bx = (pyxel.width - box_w) // 2
        by = pyxel.height // 2 - box_h // 2
        pyxel.rect(bx, by, box_w, box_h, 1)
        pyxel.rectb(bx, by, box_w, box_h, 10)
        pyxel.text(bx + 7, by + 5, msg, 10)


fen_largeur, fen_hauteur = taille_fenetre_max(NIVEAUX)
pyxel.init(fen_largeur, fen_hauteur, title="Sokoban")
pyxel.run(update, draw)
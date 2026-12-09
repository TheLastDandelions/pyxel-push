import pyxel
from niveaux import charger_niveau, find_cases
from gameplay import deplacer_joueur

TILE = 16
NIVEAUX = ["niveau1.txt", "niveau2.txt", "niveau3.txt"]


def est_victoire(grid, targets):
    if not targets:
        return False
    return all(grid[tr][tc] == "$" for tr, tc in targets)


def dimensions_niveau(grid):
    hauteur = len(grid) * TILE
    largeur = max(len(ligne) for ligne in grid) * TILE
    return largeur, hauteur


def taille_fenetre_max(niveaux):
    max_l = 0
    max_h = 0
    for nom in niveaux:
        g = charger_niveau(nom)
        l, h = dimensions_niveau(g)
        if l > max_l:
            max_l = l
        if h > max_h:
            max_h = h
    return max_l, max_h


def construire_etat(niveau_idx):
    nom_fichier = NIVEAUX[niveau_idx]
    grid = charger_niveau(nom_fichier)
    targets = {tuple(pos) for pos in find_cases(grid, ".")}

    for tr, tc in targets:
        grid[tr][tc] = " "

    r, c = find_cases(grid, "@")[0]
    largeur, hauteur = dimensions_niveau(grid)

    return {
        "niveau_idx": niveau_idx,
        "fichier": nom_fichier,
        "grid": grid,
        "targets": targets,
        "r": r,
        "c": c,
        "coups": 0,
        "victoire": False,
        "termine": False,
        "largeur": largeur,
        "hauteur": hauteur,
    }


state = construire_etat(0)


def reset_level():
    nouvel_etat = construire_etat(state["niveau_idx"])
    state.clear()
    state.update(nouvel_etat)


def niveau_suivant():
    prochain_idx = state["niveau_idx"] + 1
    if prochain_idx < len(NIVEAUX):
        nouvel_etat = construire_etat(prochain_idx)
        state.clear()
        state.update(nouvel_etat)
    else:
        state["termine"] = True


def update():
    if pyxel.btnp(pyxel.KEY_R):
        reset_level()
        return

    if state["termine"]:
        return

    if state["victoire"]:
        if pyxel.btnp(pyxel.KEY_SPACE):
            niveau_suivant()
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
        ancien_r = state["r"]
        ancien_c = state["c"]
        state["r"], state["c"] = deplacer_joueur(
            state["grid"],
            state["r"],
            state["c"],
            direction,
        )
        if state["r"] != ancien_r or state["c"] != ancien_c:
            state["coups"] += 1
        state["victoire"] = est_victoire(state["grid"], state["targets"])


def draw():
    pyxel.cls(0)
    grid = state["grid"]
    targets = state["targets"]

    offset_x = (pyxel.width - state["largeur"]) // 2
    offset_y = (pyxel.height - state["hauteur"]) // 2
    if offset_y < 14:
        offset_y = 14

    # 1. Murs et caisses
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            case = grid[r][c]
            x = offset_x + c * TILE
            y = offset_y + r * TILE

            if case == "#":
                pyxel.rect(x, y, TILE, TILE, 5)
            elif case == "$":
                couleur_caisse = 11 if (r, c) in targets else 9
                pyxel.rect(x + 2, y + 2, TILE - 4, TILE - 4, couleur_caisse)

    # 2. Cibles visibles
    for tr, tc in targets:
        cx = offset_x + tc * TILE + TILE // 2
        cy = offset_y + tr * TILE + TILE // 2
        rayon = 2 if grid[tr][tc] == "$" else 4
        pyxel.circ(cx, cy, rayon, 10)

    # 3. Joueur au-dessus
    px = offset_x + state["c"] * TILE + TILE // 2
    py = offset_y + state["r"] * TILE + TILE // 2
    pyxel.circ(px, py, TILE // 2 - 2, 11)

    # 4. Ligne d'infos en haut
    pyxel.text(4, 4, f"Coups:{state['coups']} | R:Reset | ESPACE:Suiv", 7)

    if state["termine"]:
        msg = "BRAVO !"
        tx = (pyxel.width - len(msg) * 4) // 2
        ty = pyxel.height // 2 - 3
        pyxel.rect(tx - 4, ty - 3, len(msg) * 4 + 8, 11, 1)
        pyxel.text(tx, ty, msg, 10)
    elif state["victoire"]:
        msg = "VICTOIRE !"
        tx = (pyxel.width - len(msg) * 4) // 2
        ty = pyxel.height // 2 - 3
        pyxel.rect(tx - 4, ty - 3, len(msg) * 4 + 8, 11, 1)
        pyxel.text(tx, ty, msg, 10)


fen_largeur, fen_hauteur = taille_fenetre_max(NIVEAUX)
pyxel.init(fen_largeur, fen_hauteur, title="Sokoban")
pyxel.run(update, draw)
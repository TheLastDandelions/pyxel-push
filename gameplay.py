def is_in_grid(grid,r, c):
    if r < 0 or r >= len(grid):
        return False
    if c < 0 or c >= len(grid[r]):
        return False
    return True


def next_cases(r, c, direction):
    nr = r
    nc = c
    if direction == "haut":
        nr = r - 1
    elif direction == "bas":
        nr = r + 1
    elif direction == "gauche":
        nc = c - 1
    elif direction == "droite":
        nc = c + 1
    return nr, nc

def deplacer_joueur(grid, r, c, direction):
    nr, nc = next_cases(r, c, direction)
    if not is_in_grid(grid, nr, nc):
        return r, c

    cible = grid[nr][nc]

    if cible == "#":
        return r, c

    if cible in (" ", "."):
        grid[r][c] = " "
        grid[nr][nc] = "@"
        return nr, nc

    if cible == "$":
        nnr, nnc = next_cases(nr, nc, direction)
        if is_in_grid(grid, nnr, nnc) and grid[nnr][nnc] in (" ", "."):
            grid[nnr][nnc] = "$"
            grid[nr][nc] = "@"
            grid[r][c] = " "
            return nr, nc
        return r, c

    return r, c
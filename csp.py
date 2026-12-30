"""CSP solver: keeps only legal values and fills the most limited cell first (MRV)."""
from .board import can_place, is_valid


def candidates(grid, row, col):
    """Numbers that can legally go in this empty cell (its domain)."""
    return [n for n in range(1, 10) if can_place(grid, row, col, n)]


def solve(grid):
    """Return (solution or None, number of values tried). Input is not changed."""
    if not is_valid(grid):
        return None, 0
    work = [row[:] for row in grid]
    nodes = 0

    def fill():
        nonlocal nodes
        best = None
        for r in range(9):
            for c in range(9):
                if work[r][c] == 0:
                    options = candidates(work, r, c)
                    if not options:
                        return False  # dead end: a cell has no legal value
                    if best is None or len(options) < len(best[2]):
                        best = (r, c, options)
        if best is None:
            return True  # no empty cell left
        row, col, options = best
        for num in options:
            nodes += 1
            work[row][col] = num
            if fill():
                return True
            work[row][col] = 0
        return False

    return (work if fill() else None), nodes

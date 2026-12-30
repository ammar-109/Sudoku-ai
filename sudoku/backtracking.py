"""Baseline solver: plain backtracking, no heuristics."""
from .board import can_place, is_valid


def solve(grid):
    """Return (solution or None, number of values tried). Input is not changed."""
    if not is_valid(grid):
        return None, 0
    work = [row[:] for row in grid]
    empty = [(r, c) for r in range(9) for c in range(9) if work[r][c] == 0]
    nodes = 0

    def fill(index):
        nonlocal nodes
        if index == len(empty):
            return True
        row, col = empty[index]
        for num in range(1, 10):
            if can_place(work, row, col, num):
                nodes += 1
                work[row][col] = num
                if fill(index + 1):
                    return True
                work[row][col] = 0  # undo and try the next number
        return False

    return (work if fill(0) else None), nodes

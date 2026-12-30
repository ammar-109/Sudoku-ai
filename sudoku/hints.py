"""Logic-based hints: apply a rule and explain why the number must go there."""
from .board import is_valid
from .csp import candidates


def units():
    """All rows, columns and boxes as (name, list of cells)."""
    for i in range(9):
        yield f"row {i + 1}", [(i, c) for c in range(9)]
        yield f"column {i + 1}", [(r, i) for r in range(9)]
        top, left = 3 * (i // 3), 3 * (i % 3)
        yield f"box {i + 1}", [(r, c) for r in range(top, top + 3)
                               for c in range(left, left + 3)]


def get_hint(grid):
    """Return (row, col, number, reason), or None if neither rule applies."""
    if not is_valid(grid):
        return None
    options = {(r, c): candidates(grid, r, c)
               for r in range(9) for c in range(9) if grid[r][c] == 0}

    # Rule 1 (naked single): a cell has only one legal number.
    for (r, c), nums in options.items():
        if len(nums) == 1:
            return r, c, nums[0], (
                f"Every other number is already used in this row, column or box, "
                f"so only {nums[0]} fits.")

    # Rule 2 (hidden single): a number has only one legal cell in a unit.
    for name, cells in units():
        for num in range(1, 10):
            spots = [cell for cell in cells if num in options.get(cell, [])]
            if len(spots) == 1:
                r, c = spots[0]
                return r, c, num, f"In {name}, this is the only cell where {num} can go."
    return None

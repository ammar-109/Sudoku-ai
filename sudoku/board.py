"""Board loading and rule checking. A board is a 9x9 list; 0 means empty."""


def parse(text):
    """Turn an 81-character string (0 or . for empty) into a 9x9 grid."""
    chars = [c for c in text if not c.isspace()]
    if len(chars) != 81 or any(c not in "0123456789." for c in chars):
        raise ValueError("Puzzle must have 81 characters: digits 1-9, and 0 or . for empty")
    nums = [0 if c == "." else int(c) for c in chars]
    return [nums[i:i + 9] for i in range(0, 81, 9)]


def can_place(grid, row, col, num):
    """True if num does not clash in the row, column or 3x3 box."""
    for i in range(9):
        if i != col and grid[row][i] == num:
            return False
        if i != row and grid[i][col] == num:
            return False
    top, left = 3 * (row // 3), 3 * (col // 3)
    for r in range(top, top + 3):
        for c in range(left, left + 3):
            if (r, c) != (row, col) and grid[r][c] == num:
                return False
    return True


def is_valid(grid):
    """True if the filled cells break no rule."""
    return all(grid[r][c] == 0 or can_place(grid, r, c, grid[r][c])
               for r in range(9) for c in range(9))


def show(grid):
    lines = []
    for r, row in enumerate(grid):
        if r in (3, 6):
            lines.append("------+-------+------")
        cells = [str(n) if n else "." for n in row]
        lines.append(" | ".join(" ".join(cells[i:i + 3]) for i in (0, 3, 6)))
    return "\n".join(lines)

import pytest

from main import SAMPLE
from sudoku.backtracking import solve
from sudoku.board import is_valid, parse


def test_solves_sample():
    grid = parse(SAMPLE)
    solution, nodes = solve(grid)
    assert nodes > 0
    assert is_valid(solution)
    assert all(n != 0 for row in solution for n in row)
    assert all(grid[r][c] in (0, solution[r][c]) for r in range(9) for c in range(9))


def test_rejects_rule_breaking_puzzle():
    assert solve(parse("11" + "0" * 79)) == (None, 0)


def test_rejects_wrong_length():
    with pytest.raises(ValueError):
        parse("123")

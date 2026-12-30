from main import SAMPLE
from sudoku import csp
from sudoku.board import parse
from sudoku.hints import get_hint


def test_hint_matches_solution():
    grid = parse(SAMPLE)
    row, col, num, reason = get_hint(grid)
    assert grid[row][col] == 0
    assert csp.solve(grid)[0][row][col] == num
    assert reason


def test_no_hint_for_empty_board():
    assert get_hint(parse("0" * 81)) is None


def test_no_hint_for_broken_puzzle():
    assert get_hint(parse("11" + "0" * 79)) is None

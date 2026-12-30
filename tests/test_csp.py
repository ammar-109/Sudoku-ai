from main import SAMPLE
from sudoku import backtracking, csp
from sudoku.board import parse


def test_same_answer_as_baseline():
    grid = parse(SAMPLE)
    assert csp.solve(grid)[0] == backtracking.solve(grid)[0]


def test_tries_fewer_values_than_baseline():
    grid = parse(SAMPLE)
    assert csp.solve(grid)[1] < backtracking.solve(grid)[1]


def test_rejects_rule_breaking_puzzle():
    assert csp.solve(parse("11" + "0" * 79)) == (None, 0)

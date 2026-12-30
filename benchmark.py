"""Compare both solvers on easy, medium and hard puzzles; save results.csv."""
import csv
import time

from sudoku import backtracking, csp
from sudoku.board import is_valid, parse

PUZZLES = {
    "easy": "003020600900305001001806400008102900700000008006708200002609500800203009005010300",
    "medium": "530070000600195000098000060800060003400803001700020006060000280000419005000080079",
    "hard": "100007090030020008009600500005300900010080002600004000300000010040000007007000300",
}


def run():
    rows = []
    for level, text in PUZZLES.items():
        grid = parse(text)
        for name, solver in (("backtracking", backtracking), ("csp_mrv", csp)):
            start = time.perf_counter()
            solution, nodes = solver.solve(grid)
            seconds = time.perf_counter() - start
            solved = (solution is not None and is_valid(solution)
                      and all(0 not in row for row in solution))
            rows.append([level, name, solved, nodes, round(seconds, 4)])
    return rows


def main():
    header = ["level", "solver", "solved", "nodes", "seconds"]
    rows = run()
    print("{:<8}{:<14}{:<8}{:<9}{}".format(*header))
    for row in rows:
        print("{:<8}{:<14}{!s:<8}{:<9}{}".format(*row))
    with open("results.csv", "w", newline="") as file:
        csv.writer(file).writerows([header] + rows)
    print("\nSaved to results.csv")


if __name__ == "__main__":
    main()

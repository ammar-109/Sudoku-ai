import sys
import time

from sudoku import backtracking, csp
from sudoku.board import parse, show
from sudoku.hints import get_hint

SAMPLE = ("530070000600195000098000060800060003400803001"
          "700020006060000280000419005000080079")


def main():
    try:
        grid = parse(sys.argv[1] if len(sys.argv) > 1 else SAMPLE)
    except ValueError as error:
        print(error)
        return
    print("Puzzle:\n" + show(grid))
    hint = get_hint(grid)
    if hint:
        row, col, num, reason = hint
        print(f"\nHint: row {row + 1}, column {col + 1} = {num}\nWhy: {reason}")
    results = []
    for name, solver in (("Backtracking", backtracking), ("CSP + MRV", csp)):
        start = time.perf_counter()
        solution, nodes = solver.solve(grid)
        results.append((name, nodes, time.perf_counter() - start))
    if solution is None:
        print("\nNo solution (puzzle breaks the rules or is impossible).")
        return
    print("\nSolution:\n" + show(solution))
    print("\nComparison:")
    for name, nodes, seconds in results:
        print(f"{name:<14} nodes: {nodes:<8} time: {seconds:.4f}s")


if __name__ == "__main__":
    main()

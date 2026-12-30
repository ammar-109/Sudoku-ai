import sys
import time

from sudoku.backtracking import solve
from sudoku.board import parse, show

SAMPLE = ("530070000600195000098000060800060003400803001"
          "700020006060000280000419005000080079")


def main():
    try:
        grid = parse(sys.argv[1] if len(sys.argv) > 1 else SAMPLE)
    except ValueError as error:
        print(error)
        return
    print("Puzzle:\n" + show(grid))
    start = time.perf_counter()
    solution, nodes = solve(grid)
    seconds = time.perf_counter() - start
    if solution is None:
        print("\nNo solution (puzzle breaks the rules or is impossible).")
        return
    print("\nSolution:\n" + show(solution))
    print(f"\nNodes tried: {nodes}  Time: {seconds:.4f}s")


if __name__ == "__main__":
    main()

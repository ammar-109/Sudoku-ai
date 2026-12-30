# Sudoku AI Solver

Introduction to Artificial Intelligence, Complex Computing Problem (C02: Intelligent puzzle solver suite).

## Problem
People who get stuck on a Sudoku usually see only the final answer. This system solves the puzzle, explains the next logical step, and compares two solving methods.

## Features
- Input validation against the Sudoku rules
- Baseline backtracking solver
- CSP solver with the MRV heuristic
- Logic-based hints with a reason
- Tkinter screen (`app.py`) and command line (`main.py`)
- Benchmark on easy, medium and hard puzzles

## Technology
Python 3, Tkinter (screen), pytest (tests).

## Install and run
    pip install -r requirements.txt
    python main.py
    python app.py
    python benchmark.py
    python -m pytest

On Windows you can also run `run_tests.py`, which creates `.venv`, installs pytest and runs the tests.
No API keys or environment variables are needed.

## Sample input and output
Input is 81 characters, row by row, with 0 or . for an empty cell:

    python main.py 530070000600195000098000060800060003400803001700020006060000280000419005000080079

The program prints the puzzle, the hint `row 5, column 5 = 5`, the solution and the node counts (backtracking 4208, CSP + MRV 51).

## Results
Nodes = values tried. Timings from the test machine are in `results.csv`.

| Level | Backtracking | CSP + MRV |
|---|---|---|
| Easy | 200 | 49 |
| Medium | 4208 | 51 |
| Hard | 8969 | 217 |

## Course concepts
| Concept | Where |
|---|---|
| Goal-based agent (PEAS) | the whole system, see FLOW.md |
| Uninformed search (depth-first backtracking) | `sudoku/backtracking.py` |
| CSP with MRV heuristic | `sudoku/csp.py` |
| Logic: IF-THEN rules | `sudoku/hints.py` |

## Limitations
- CSP + MRV tries fewer values but is not always faster.
- Hints use only two rules, so some puzzles get no hint.
- The solver returns one solution and does not check that it is the only one.

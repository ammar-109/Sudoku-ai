# Guide for AI coding agents

## Project
Sudoku solver with a baseline, a CSP + MRV solver and logic hints.

## Structure
`sudoku/` core logic, `tests/` pytest tests, `app.py` screen, `main.py` command line, `benchmark.py` comparison.

## Conventions
- Small functions with docstrings
- A board is a 9x9 list, 0 means empty
- Solvers return `(solution or None, nodes)` and do not change the input

## Constraints
- Standard library only, except pytest
- No API keys, virtual environments or cache files in the repository
- Run `python -m pytest` before committing

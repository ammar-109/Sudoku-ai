# Decisions

| Decision | Why | Alternative | Trade-off |
|---|---|---|---|
| Sudoku solver (C02) | Offline, clear rules, measurable | Timetable optimizer | Smaller real-world scope |
| Keep plain backtracking | Gives a baseline for comparison | Only one solver | Extra code |
| MRV heuristic | Fill the most limited cell first, fail early | Fixed cell order | Recomputes options at every step |
| Domains computed when needed | Simple, easy to explain | Arc consistency (AC-3) | Slower per step |
| Two hint rules (naked and hidden single) | Each gives a clear reason | Take the answer from the solver | Some puzzles get no hint |
| Tkinter screen | Comes with Python, no extra install | Streamlit | Basic appearance |
| pytest | Short, readable tests | Manual checking | One dependency |

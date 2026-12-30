# System flow

```mermaid
flowchart TD
    A[Input: app.py or main.py] --> B[board.py: parse and validate]
    B -->|invalid| X[Error message]
    B -->|valid| C{Action}
    C -->|hint| D[hints.py: logic rules]
    C -->|baseline| E[backtracking.py]
    C -->|smart solve| F[csp.py: CSP + MRV]
    D --> G[Output: number and reason]
    E --> H[Output: solution, nodes, time]
    F --> H
```

`benchmark.py` runs both solvers on three puzzles and writes `results.csv`.
`hints.py` also uses the candidate function from `csp.py`.

## PEAS
- Performance: correct solution, few nodes, low time
- Environment: 9x9 Sudoku grid
- Actuators: write or remove a number, show a hint
- Sensors: read filled and empty cells

Environment type: fully observable, deterministic, sequential, static, discrete, single-agent.

## CSP
- Variables: empty cells
- Domains: numbers 1 to 9 that are still legal
- Constraints: no repeat in a row, column or 3x3 box

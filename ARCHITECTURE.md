# Architecture

```mermaid
flowchart LR
    subgraph Interface
      app[app.py]
      main[main.py]
      bench[benchmark.py]
    end
    subgraph Core[sudoku package]
      board[board.py]
      back[backtracking.py]
      csp[csp.py]
      hints[hints.py]
    end
    app --> board & back & csp & hints
    main --> board & back & csp & hints
    bench --> board & back & csp
    back --> board
    csp --> board
    hints --> board & csp
    tests[tests] --> Core
```

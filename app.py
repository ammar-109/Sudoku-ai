"""Simple Tkinter screen: type a puzzle, then get a hint or solve it."""
import time
import tkinter as tk

from main import SAMPLE
from sudoku import backtracking, csp
from sudoku.board import is_valid, parse
from sudoku.hints import get_hint

SOLVERS = {"Backtracking": backtracking, "CSP + MRV": csp}


class App:
    def __init__(self, root):
        root.title("Sudoku AI Solver")
        frame = tk.Frame(root, padx=10, pady=10)
        frame.pack()
        self.cells = []
        for r in range(9):
            row = []
            for c in range(9):
                color = "#dde8ff" if (r // 3 + c // 3) % 2 == 0 else "white"
                cell = tk.Entry(frame, width=2, font=("Arial", 20),
                                justify="center", bg=color, fg="black")
                cell.grid(row=r, column=c, padx=1, pady=1)
                row.append(cell)
            self.cells.append(row)

        buttons = tk.Frame(root)
        buttons.pack()
        for text, action in (("Sample", self.load_sample), ("Hint", self.hint),
                             ("Backtracking", lambda: self.solve("Backtracking")),
                             ("CSP + MRV", lambda: self.solve("CSP + MRV")),
                             ("Clear", self.clear)):
            tk.Button(buttons, text=text, command=action).pack(side="left", padx=3)

        self.message = tk.Label(root, wraplength=380, pady=10,
                                text="Type a puzzle or press Sample.")
        self.message.pack()

    def read(self):
        """Return the grid from the screen, or None with a message if invalid."""
        text = "".join(cell.get().strip() or "0" for row in self.cells for cell in row)
        try:
            grid = parse(text)
        except ValueError:
            self.message.config(text="Use only one digit (1-9) in each box.")
            return None
        if not is_valid(grid):
            self.message.config(text="This puzzle breaks the Sudoku rules.")
            return None
        return grid

    def write(self, grid):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].delete(0, "end")
                if grid[r][c]:
                    self.cells[r][c].insert(0, str(grid[r][c]))

    def load_sample(self):
        self.write(parse(SAMPLE))
        self.message.config(text="Sample puzzle loaded.")

    def clear(self):
        self.write(parse("0" * 81))
        self.message.config(text="Board cleared.")

    def hint(self):
        grid = self.read()
        if grid is None:
            return
        result = get_hint(grid)
        if result is None:
            self.message.config(text="No simple hint found. Try a solver.")
            return
        row, col, num, reason = result
        self.cells[row][col].insert(0, str(num))
        self.message.config(text=f"Row {row + 1}, column {col + 1} = {num}. {reason}")

    def solve(self, name):
        grid = self.read()
        if grid is None:
            return
        start = time.perf_counter()
        solution, nodes = SOLVERS[name].solve(grid)
        seconds = time.perf_counter() - start
        if solution is None:
            self.message.config(text="This puzzle has no solution.")
            return
        self.write(solution)
        self.message.config(text=f"{name}: {nodes} nodes, {seconds:.4f} seconds")


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()

"""Tkinter window that animates BFS and A* step by step."""
import tkinter as tk

from astar import astar
from bfs import bfs
from heuristics import euclidean, manhattan

ALGORITHMS = {
    "BFS": bfs,
    "A* Manhattan": lambda m: astar(m, manhattan),
    "A* Euclidean": lambda m: astar(m, euclidean),
}


def run_gui(mazes):
    """mazes is a dictionary: name -> Maze."""
    window = tk.Tk()
    window.title("CS313 Maze Solver")

    maze_name = tk.StringVar(value=next(iter(mazes)))
    algorithm = tk.StringVar(value="BFS")
    speed = tk.IntVar(value=40)             # milliseconds between steps
    status = tk.StringVar(value="Choose a maze and an algorithm, then press Solve.")

    bar = tk.Frame(window)
    bar.pack(padx=8, pady=8)
    canvas = tk.Canvas(window, bg="white", highlightthickness=0)
    canvas.pack(padx=8)
    tk.Label(window, textvariable=status).pack(pady=6)

    state = {"job": None, "size": 30}

    def paint(cell, color):
        s = state["size"]
        r, c = cell
        canvas.create_rectangle(c * s, r * s, (c + 1) * s, (r + 1) * s,
                                fill=color, outline="#cccccc")

    def draw_maze(*_):
        if state["job"]:                    # stop a running animation
            window.after_cancel(state["job"])
            state["job"] = None
        maze = mazes[maze_name.get()]
        state["size"] = min(40, 600 // max(maze.height, maze.width))
        canvas.delete("all")
        canvas.config(width=maze.width * state["size"], height=maze.height * state["size"])
        for r in range(maze.height):
            for c in range(maze.width):
                paint((r, c), "white" if maze.is_free((r, c)) else "#222222")
        paint(maze.start, "#2e9e4f")
        paint(maze.goal, "#d33a2c")

    def solve():
        draw_maze()
        maze = mazes[maze_name.get()]
        result = ALGORITHMS[algorithm.get()](maze)
        steps = [(cell, "#9cc8f5") for cell in result["explored_order"]]
        steps += [(cell, "#ffc83d") for cell in (result["path"] or [])]

        def animate(i):
            if i == len(steps):
                cost = result["cost"] if result["path"] else "no solution"
                status.set(f"Nodes explored: {result['nodes_explored']}    Path cost: {cost}")
                state["job"] = None
                return
            cell, color = steps[i]
            if cell not in (maze.start, maze.goal):
                paint(cell, color)
            state["job"] = window.after(speed.get(), animate, i + 1)

        status.set("Searching...")
        animate(0)

    tk.OptionMenu(bar, maze_name, *mazes, command=draw_maze).pack(side="left")
    tk.OptionMenu(bar, algorithm, *ALGORITHMS).pack(side="left")
    tk.Button(bar, text="Solve", command=solve).pack(side="left", padx=6)
    tk.Scale(bar, from_=1, to=200, orient="horizontal", variable=speed,
             label="delay (ms)").pack(side="left")

    draw_maze()
    window.mainloop()

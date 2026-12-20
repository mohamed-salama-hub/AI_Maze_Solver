"""Run the experiments or open the animation.

python main.py           run the test cases and write test_results.csv
python main.py --gui     open the step-by-step window
python main.py --bulk    compare the methods on 100 random mazes
"""
import csv
import json
import statistics
import sys
import time
from pathlib import Path

from astar import astar
from bfs import bfs
from heuristics import euclidean, manhattan
from maze import Maze, random_maze

TEST_DIR = Path(__file__).resolve().parent.parent / "02_Test_Cases"

METHODS = {
    "BFS": bfs,
    "A* (Manhattan)": lambda m: astar(m, manhattan),
    "A* (Euclidean)": lambda m: astar(m, euclidean),
}


def load_tests():
    with open(TEST_DIR / "test_cases.json", encoding="utf-8") as f:
        return json.load(f)


def timed(method, maze, repeats=200):
    """Median time in milliseconds over several runs (one run is too noisy)."""
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        result = method(maze)
        times.append((time.perf_counter() - start) * 1000)
    return result, statistics.median(times)


def run_tests():
    rows = []
    for test in load_tests():
        maze = Maze(test["grid"])
        best_cost = bfs(maze)["cost"]       # BFS is optimal when every step costs 1
        for name, method in METHODS.items():
            result, ms = timed(method, maze)
            if result["path"] is None:
                cost, optimal = "-", "no solution"
            else:
                cost = result["cost"]
                optimal = "yes" if cost == best_cost else "no"
            rows.append({"test": test["id"], "difficulty": test["difficulty"],
                         "size": f"{maze.height}x{maze.width}", "method": name,
                         "nodes": result["nodes_explored"], "time_ms": f"{ms:.3f}",
                         "cost": cost, "optimal": optimal})

    with open(TEST_DIR / "test_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print("  ".join(f"{str(v):<14}" for v in row.values()))


def run_bulk(count=100):
    totals = {name: 0 for name in METHODS}
    solved, seed, mismatches = 0, 0, 0
    while solved < count:
        maze = random_maze(25, 25, 0.25, seed)
        seed += 1
        best = bfs(maze)
        if best["path"] is None:            # skip mazes with no solution
            continue
        solved += 1
        for name, method in METHODS.items():
            result = method(maze)
            totals[name] += result["nodes_explored"]
            mismatches += result["cost"] != best["cost"]
    print(f"{count} solvable 25x25 mazes (seeds 0-{seed - 1}), cost mismatches: {mismatches}")
    for name, total in totals.items():
        print(f"{name:<16} average nodes explored: {total / count:.1f}")


if __name__ == "__main__":
    if "--gui" in sys.argv:
        from visualization import run_gui
        run_gui({t["id"]: Maze(t["grid"]) for t in load_tests()})
    elif "--bulk" in sys.argv:
        run_bulk()
    else:
        run_tests()

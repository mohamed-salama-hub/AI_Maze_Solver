"""A* Search, written from scratch."""
import heapq   # a priority queue, it does not solve anything

from heuristics import manhattan
from maze import make_result, rebuild_path


def astar(maze, heuristic=manhattan):
    start_h = heuristic(maze.start, maze.goal)
    # Each entry is (f, h, order, cell). Smallest f first; ties go to the smallest h,
    # then to the oldest entry.
    frontier = [(start_h, start_h, 0, maze.start)]
    g = {maze.start: 0}                     # best known cost from the start
    parent = {maze.start: None}
    closed = set()                          # cells already expanded
    explored = []
    order = 0

    while frontier:
        _, _, _, cell = heapq.heappop(frontier)
        if cell in closed:                  # an old, worse copy of the same cell
            continue
        closed.add(cell)
        explored.append(cell)

        if maze.is_goal(cell):
            return make_result(rebuild_path(parent, cell), explored)

        for next_cell in maze.neighbors(cell):
            new_g = g[cell] + 1             # step cost c = 1
            if next_cell not in g or new_g < g[next_cell]:
                g[next_cell] = new_g
                parent[next_cell] = cell
                h = heuristic(next_cell, maze.goal)
                order += 1
                heapq.heappush(frontier, (new_g + h, h, order, next_cell))

    return make_result(None, explored)

"""Breadth-First Search, written from scratch."""
from collections import deque   # a plain queue, it does not solve anything

from maze import make_result, rebuild_path


def bfs(maze):
    frontier = deque([maze.start])          # FIFO queue: oldest cell comes out first
    parent = {maze.start: None}             # also remembers which cells were already seen
    explored = []

    while frontier:
        cell = frontier.popleft()
        explored.append(cell)

        if maze.is_goal(cell):
            return make_result(rebuild_path(parent, cell), explored)

        for next_cell in maze.neighbors(cell):
            if next_cell not in parent:     # never add the same cell twice
                parent[next_cell] = cell
                frontier.append(next_cell)

    return make_result(None, explored)      # queue is empty: no path exists

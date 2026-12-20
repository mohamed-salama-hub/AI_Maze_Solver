"""Heuristic functions h(n): an estimate of the remaining cost to the goal."""
import math


def manhattan(cell, goal):
    """Rows away + columns away. The exact distance if there were no walls."""
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def euclidean(cell, goal):
    """Straight-line distance. Always <= Manhattan, so it is a weaker estimate."""
    return math.hypot(cell[0] - goal[0], cell[1] - goal[1])

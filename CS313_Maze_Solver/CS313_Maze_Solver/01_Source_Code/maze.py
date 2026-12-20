"""The maze environment: the grid, legal moves and the transition function."""
import random

WALL = "#"

# Actions in a fixed order, so every run gives the same result.
ACTIONS = {"Up": (-1, 0), "Right": (0, 1), "Down": (1, 0), "Left": (0, -1)}


class Maze:
    def __init__(self, rows):
        """rows is a list of equal-length strings: '#' wall, '.' free, 'S' start, 'G' goal."""
        self.grid = rows
        self.height = len(rows)
        self.width = len(rows[0])
        self.start = self._find("S")
        self.goal = self._find("G")

    def _find(self, symbol):
        for r, row in enumerate(self.grid):
            if symbol in row:
                return (r, row.index(symbol))
        raise ValueError("Maze has no " + symbol)

    def is_free(self, cell):
        r, c = cell
        return 0 <= r < self.height and 0 <= c < self.width and self.grid[r][c] != WALL

    def transition(self, state, action):
        """T(s, a): the cell reached by doing `action` in `state`."""
        dr, dc = ACTIONS[action]
        return (state[0] + dr, state[1] + dc)

    def actions(self, state):
        """A(s): the moves that stay inside the maze and do not hit a wall."""
        return [a for a in ACTIONS if self.is_free(self.transition(state, a))]

    def neighbors(self, state):
        return [self.transition(state, a) for a in self.actions(state)]

    def is_goal(self, state):
        return state == self.goal

    def free_cells(self):
        """Size of the state space: rows * columns - walls."""
        return self.height * self.width - sum(row.count(WALL) for row in self.grid)


def rebuild_path(parent, goal):
    """Follow parent links from the goal back to the start."""
    path = []
    cell = goal
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    path.reverse()
    return path


def make_result(path, explored):
    """The same result format for every algorithm."""
    return {
        "path": path,                                   # None if there is no solution
        "cost": len(path) - 1 if path else None,        # every step costs 1
        "nodes_explored": len(explored),                # cells taken out of the frontier
        "explored_order": explored,                     # used by the animation
    }


def random_maze(height, width, wall_ratio, seed):
    """A reproducible random maze: the same seed always gives the same maze."""
    rng = random.Random(seed)
    grid = [[WALL if rng.random() < wall_ratio else "." for _ in range(width)]
            for _ in range(height)]
    grid[0][0] = "S"
    grid[height - 1][width - 1] = "G"
    return Maze(["".join(row) for row in grid])

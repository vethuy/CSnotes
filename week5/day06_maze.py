"""Week 5 . Weekend project . a maze solver: parse, BFS, directions.

RUN THE TESTS:   python -m pytest week5/day06_test_maze.py -v

This file is the Week-5 entry for the capstone (`algo-lab`): a maze read from
text, a shortest route found with BFS, and the route written as U/D/L/R
letters. Every function is a stub - the docstring is the contract and the
test file is how the contract gets checked.

The grid is a list of equal-length strings. `#` is a wall; `S` is the start,
`G` is the goal, and every other character is floor you may walk on. Movement
is four-way (up, down, left, right), never diagonal.

Nothing here prints. Results are returned; the check block is the test file,
not a `print("all drills pass")` line.
"""


def parse_maze(text):
    """Return (grid, start, goal) from the maze text.

    Blank lines are ignored. Every remaining line is a row, all rows must have
    the same length, and there must be exactly one "S" and exactly one "G".
    Any violation is ValueError. grid is the list of row strings with S and G
    still in place; start and goal are their (row, col) tuples.

    parse_maze("S..\\n.#.\\n..G")
        -> (["S..", ".#.", "..G"], (0, 0), (2, 2))
    parse_maze("S.\\n.G")   -> (["S.", ".G"], (0, 0), (1, 1))
    parse_maze("S..")       -> ValueError (no G)
    """
    raise NotImplementedError("parse_maze")


def bfs_shortest_path(grid, start, goal):
    """Return one shortest path from start to goal as a list of cells, or None.

    The path starts at start and ends at goal, both included, and every step
    is four-way adjacent. "#" is a wall; every other character is open. start
    and goal must be inside the grid and open, otherwise ValueError. When goal
    is unreachable the answer is None. start == goal returns [start]. Must not
    modify grid.

    bfs_shortest_path(["S..", ".#.", "..G"], (0, 0), (2, 2)) has length 5
        and starts [(0, 0), ...] and ends [..., (2, 2)].
    bfs_shortest_path(["S#", "#G"], (0, 0), (1, 1))  -> None
    bfs_shortest_path(["S"], (0, 0), (0, 0))         -> [(0, 0)]
    """
    raise NotImplementedError("bfs_shortest_path")


def path_to_directions(path):
    """Return the path as a string of U, D, L and R moves.

    Each character describes the step from one cell to the next: up is row
    minus 1 (U), down is row plus 1 (D), left is col minus 1 (L), right is
    col plus 1 (R). A one-cell path is "", and so is an empty path. Consecutive
    cells that are not side-adjacent raise ValueError.

    path_to_directions([(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)])  -> "DDRR"
    path_to_directions([(1, 1), (0, 1)])                          -> "U"
    path_to_directions([(0, 0)])                                  -> ""
    """
    raise NotImplementedError("path_to_directions")


def solve_maze(text):
    """Return the shortest route through the maze as U/D/L/R letters, or None.

    parse_maze reads the text, bfs_shortest_path finds a route, and
    path_to_directions writes it. If no route exists, return None. A maze with
    no path between S and G still parses; only a malformed grid is ValueError.

    solve_maze("S..\\n.#.\\n..G")  -> "DDRR" or "RRDD" (both are 4 steps)
    solve_maze("S#\\n#G")         -> None
    """
    raise NotImplementedError("solve_maze")

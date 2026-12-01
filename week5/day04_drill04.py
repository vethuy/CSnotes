"""Week 5 . Day 4 . BFS: a queue of cells, a set of visited, a parent map.

RUN THE CHECKS:   python week5/day04_drill04.py

RULES
-----
1. Every function RETURNS its result. Nothing above the check block prints.
2. No input() in this file.
3. Do not modify the argument unless the contract says you may.
4. Look up syntax only when a name is missing; 5 minutes maximum, then ask.
5. The check block at the bottom is the acceptance test. Do not edit it.

THE POINT: BFS finds the shortest path in an unweighted grid because it
expands every cell at distance 1 before any cell at distance 2. The queue is
what makes that true; a stack with the same code would walk a path, not the
shortest one. The parent map is what turns "I got there" into the route.

LOAD: 1 drill, 3 functions, about 20-25 minutes. Draw the 3x3 grid and number
each cell with its distance before you write `distance_map`.
"""


def distance_map(grid, start):
    """Return {cell: steps} for every open cell reachable from start.

    grid is a list of equal-length strings; "#" is a wall and every other
    character is open. start is an (row, col) in the grid and must be open,
    otherwise ValueError. The start cell's distance is 0. Four-way movement
    only. Unreachable cells are left out of the dict. Must not modify grid.

    distance_map(["S..", ".#.", "..."], (0, 0))[(0, 0)]  -> 0
    distance_map(["S..", ".#.", "..."], (0, 0))[(0, 2)]  -> 2
    distance_map(["S..", ".#.", "..."], (0, 0))[(2, 2)]  -> 4
    distance_map(["S#"], (0, 0))                         -> {(0, 0): 0}
    """
    raise NotImplementedError("distance_map")


def shortest_path(grid, start, goal):
    """Return the cells of one shortest path from start to goal, or None.

    The returned list starts at start and ends at goal, both included, and
    every step is four-way adjacent. grid, walls and validation are as in
    distance_map; additionally goal must be inside the grid and open. When no
    path exists return None, not []. start == goal returns [start]. Must not
    modify grid.

    shortest_path(["S..", "##.", "..."], (0, 0), (2, 2))
        -> [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
    shortest_path(["S."], (0, 0), (0, 1))       -> [(0, 0), (0, 1)]
    shortest_path(["S."], (0, 0), (0, 0))       -> [(0, 0)]
    shortest_path(["S#", "#G"], (0, 0), (1, 1))  -> None
    """
    raise NotImplementedError("shortest_path")


def farthest_cell(grid, start):
    """Return ((row, col), steps) for the reachable cell farthest from start.

    Ties go to the smallest (row, col) in reading order. The start cell alone
    returns ((start), 0). Validation is as in distance_map. Must not modify
    grid.

    farthest_cell(["S..", "..."], (0, 0))              -> ((1, 2), 3)
    farthest_cell(["...", ".S.", "..."], (1, 1))       -> ((0, 0), 2)
    farthest_cell(["S"], (0, 0))                       -> ((0, 0), 0)
    """
    raise NotImplementedError("farthest_cell")


# --------------------------------------------------------------------------
# CHECKS - do not edit below this line
# --------------------------------------------------------------------------
if __name__ == "__main__":
    GRID = ["S..", ".#.", "..."]

    # distance_map
    distances = distance_map(GRID, (0, 0))
    assert distances[(0, 0)] == 0
    assert distances[(0, 1)] == 1
    assert distances[(1, 0)] == 1
    assert distances[(0, 2)] == 2
    assert distances[(2, 2)] == 4
    assert (1, 1) not in distances, "a wall is never a reachable cell"
    assert len(distances) == 8
    assert distance_map(GRID, (0, 1))[(2, 2)] == 3
    assert distance_map(["S#"], (0, 0)) == {(0, 0): 0}
    assert GRID == ["S..", ".#.", "..."], "distance_map must not modify grid"
    for bad in ((1, 1), (5, 0), (0, -1)):
        try:
            distance_map(GRID, bad)
        except ValueError:
            pass
        else:
            raise AssertionError("distance_map must reject start " + repr(bad))

    # shortest_path
    assert shortest_path(["S..", "##.", "..."], (0, 0), (2, 2)) == [
        (0, 0),
        (0, 1),
        (0, 2),
        (1, 2),
        (2, 2),
    ]
    assert shortest_path(["S."], (0, 0), (0, 1)) == [(0, 0), (0, 1)]
    assert shortest_path(["S."], (0, 0), (0, 0)) == [(0, 0)]
    assert shortest_path(["S#", "#G"], (0, 0), (1, 1)) is None
    assert shortest_path(["S#", "##", "G."], (0, 0), (2, 0)) is None
    path = shortest_path(GRID, (0, 0), (2, 2))
    assert path is not None and path[0] == (0, 0) and path[-1] == (2, 2)
    for a, b in zip(path, path[1:]):
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1, "path steps must be adjacent"
    assert len(path) - 1 == distance_map(GRID, (0, 0))[(2, 2)]
    try:
        shortest_path(GRID, (0, 0), (1, 1))
    except ValueError:
        pass
    else:
        raise AssertionError("shortest_path must reject a wall goal")

    # farthest_cell
    assert farthest_cell(["S..", "..."], (0, 0)) == ((1, 2), 3)
    assert farthest_cell(["...", ".S.", "..."], (1, 1)) == ((0, 0), 2)
    assert farthest_cell(["S"], (0, 0)) == ((0, 0), 0)
    assert farthest_cell(["S#", ".."], (0, 0)) == ((1, 1), 2)
    try:
        farthest_cell(GRID, (1, 1))
    except ValueError:
        pass
    else:
        raise AssertionError("farthest_cell must reject a wall start")

    print("all drills pass")

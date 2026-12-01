"""Week 5 . Weekend project . twelve tests, twelve edges of a maze solver.

RUN THE TESTS:   python -m pytest week5/day06_test_maze.py -v

Run it from the CSnotes folder. Every test starts as `raise NotImplementedError`,
so the first run says 12 failed. Replace that one line with asserts until the
report says 12 passed. Do not rename a test, do not delete one, and do not
weaken `day06_maze.py` to make a test easier - the docstring is the claim, and
the code either keeps it or does not.

The tests are the solver's contract cut into pieces:

    parsing: good maze, blanks, no goal, two starts, ragged rows
    search:  shortest length, adjacency, no route, start == goal, bad start
    output:  letters, rejected jumps, solve_maze with and without a route

If a test fails, read the assert pytest points at, then the function it calls.
`-x` stops at the first failure.
"""

from day06_maze import (
    bfs_shortest_path,
    parse_maze,
    path_to_directions,
    solve_maze,
)


def test_parse_maze_returns_start_and_goal():
    """Maze "S..\\n.#.\\n..G" -> grid ["S..", ".#.", "..G"], start (0, 0), goal (2, 2)."""
    raise NotImplementedError("test_parse_maze_returns_start_and_goal")


def test_parse_maze_ignores_blank_lines():
    """Maze "S.\\n\\n.G" parses to two rows, and S and G stay at (0, 0) and (1, 1)."""
    raise NotImplementedError("test_parse_maze_ignores_blank_lines")


def test_parse_maze_rejects_missing_goal():
    """Maze "S.." has no G, so parse_maze raises ValueError."""
    raise NotImplementedError("test_parse_maze_rejects_missing_goal")


def test_parse_maze_rejects_two_starts():
    """Maze "S.S\\n..G" has two S characters, so parse_maze raises ValueError."""
    raise NotImplementedError("test_parse_maze_rejects_two_starts")


def test_parse_maze_rejects_ragged_rows():
    """Maze "S..\\n.G" has rows of different widths, so parse_maze raises ValueError."""
    raise NotImplementedError("test_parse_maze_rejects_ragged_rows")


def test_bfs_path_has_shortest_length():
    """The 3x3 maze with a wall at (1, 1) is four steps from (0, 0) to (2, 2), so the path has five cells."""
    raise NotImplementedError("test_bfs_path_has_shortest_length")


def test_bfs_path_is_adjacent_end_to_end():
    """The returned path starts at start, ends at goal, and every step changes one coordinate by one."""
    raise NotImplementedError("test_bfs_path_is_adjacent_end_to_end")


def test_bfs_returns_none_when_walled_off():
    """Maze "S#\\n#G" has no route, so the answer is None, not an empty list."""
    raise NotImplementedError("test_bfs_returns_none_when_walled_off")


def test_bfs_start_equals_goal():
    """A one-cell path from a cell to itself is [start]."""
    raise NotImplementedError("test_bfs_start_equals_goal")


def test_bfs_rejects_wall_start():
    """Maze "S#\\n.." with start (0, 1) is a wall, so bfs_shortest_path raises ValueError."""
    raise NotImplementedError("test_bfs_rejects_wall_start")


def test_path_to_directions_letters():
    """[(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)] -> "DDRR"; one cell -> ""; a jump raises ValueError."""
    raise NotImplementedError("test_path_to_directions_letters")


def test_solve_maze_route_and_no_route():
    """The 3x3 maze solves to "DDRR" or "RRDD"; "S#\\n#G" solves to None."""
    raise NotImplementedError("test_solve_maze_route_and_no_route")

"""Reading lab 3 - the same cell, four answers that depend on the edge.

READ FIRST, RUN LATER (20 minutes)
 1. Read the two functions and the seven calls. No terminal yet.
 2. Write your answers in the PREDICTION block at the bottom.
 3. Only then run:  python week5/day03_readinglab3.py
 4. Answer in journal.md: the corner cell has two neighbours and the centre
    has four - which line of `neighbours` is doing that filtering?

The order up, down, left, right is a choice, not a fact. Tomorrow's BFS will
visit cells in exactly the order this function hands them over, so the order
decides which of two equally short paths gets found.

Source: own snippet.
"""


def parse_grid(text):
    rows = [line for line in text.splitlines() if line]
    if not rows:
        raise ValueError("empty grid")
    width = len(rows[0])
    for row in rows:
        if len(row) != width:
            raise ValueError("ragged grid")
    return rows


def neighbours(grid, cell):
    row, col = cell
    found = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < len(grid) and 0 <= c < len(grid[r]):
            found.append((r, c))
    return found


if __name__ == "__main__":
    print("1)", neighbours(["abc", "def"], (0, 0)))
    print("2)", neighbours(["abc", "def"], (1, 1)))
    print("3)", neighbours(["ab"], (0, 0)))
    print("4)", neighbours(["abc", "def"], (1, 2)))
    print("5)", parse_grid("ab\n\ncd"))
    try:
        parse_grid("ab\nc")
    except ValueError as error:
        print("6)", type(error).__name__, "-", error)
    try:
        parse_grid("\n\n")
    except ValueError as error:
        print("7)", type(error).__name__, "-", error)


'''PREDICTION - write before running.

1)neighbours(["abc", "def"], (0, 0))
   a   b   c    a is (0,0)-->neighbours[(1,0),(0,1)]
   d   e   f
2)neighbours(["abc", "def"], (1, 1)) e is (1,1)-->neighbours[(0,1),(1,0),(1,2)]
3)neighbours(["ab"], (0, 0)) a is (0,0)-->neightbours[(0,1)]
4)neighbours(["abc", "def"], (1, 2)) f is (1,2)-->neighbours[(0,2),(1,1)]
5)parse_grid("ab\n\ncd")) =['ab','cd']
6)parse_grid("ab\nc") raise ValueError:"ragged grid"
7)parse_grid("\n\n") raise ValueError:"empty grid"

ACTUAL - paste after running.

1) [(1, 0), (0, 1)]
2) [(0, 1), (1, 0), (1, 2)]
3) [(0, 1)]
4) [(0, 2), (1, 1)]
5) ['ab', 'cd']
6) ValueError - ragged grid
7) ValueError - empty grid
7/7 


'''

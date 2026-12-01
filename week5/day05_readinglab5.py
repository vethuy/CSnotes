"""Reading lab 5 - DFS with an explicit stack, and the regions it collects.

READ FIRST, RUN LATER (20 minutes)
 1. Read the function and the calls. No terminal yet.
 2. Write your answers in the PREDICTION block at the bottom.
 3. Only then run:  python week5/day05_readinglab5.py
 4. Answer in journal.md: the stack is filled with all four neighbours, but
    the pop order is not up, down, left, right - why not?

`flood` is the same idea as BFS, with `stack.pop()` instead of `queue.popleft()`.
The visited set is checked when a cell is popped, not when it is pushed, so a
cell can sit in the stack twice; the duplicate is skipped by the `if` at the
top. `regions` walks the grid in reading order, and every flood claims one
whole region.

Source: own snippet.
"""


def neighbours(grid, cell):
    row, col = cell
    found = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < len(grid) and 0 <= c < len(grid[r]):
            found.append((r, c))
    return found


def flood(grid, start, seen):
    ch = grid[start[0]][start[1]]
    stack = [start]
    order = []
    while stack:
        cell = stack.pop()
        if cell in seen:
            continue
        seen.add(cell)
        order.append(cell)
        for nxt in neighbours(grid, cell):
            if grid[nxt[0]][nxt[1]] == ch and nxt not in seen:
                stack.append(nxt)
    return order


def regions(grid, background="."):
    seen = set()
    found = []
    for row, line in enumerate(grid):
        for col, ch in enumerate(line):
            if ch != background and (row, col) not in seen:
                cells = flood(grid, (row, col), seen)
                found.append((ch, len(cells), cells))
    return found


if __name__ == "__main__":
    grid = ["aa.", "a.b", ".bb"]
    print("1) grid:", grid)
    print("2) regions:")
    for ch, size, cells in regions(grid):
        print("   ", ch, "size", size, "cells", cells)
    print("3) diagonal a:", regions(["a.", ".a"]))
    print("4) one row:", regions(["aaa"]))
    print("5) empty regions:", regions(["..."]))
    print("6) seen after flood:", len(flood(grid, (0, 0), set())))


'''PREDICTION - write before running.

1)
2)
3)
4)
5)
6)

ACTUAL - paste after running.

1)
2)
3)
4)
5)
6)


'''

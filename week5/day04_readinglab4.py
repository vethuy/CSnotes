"""Reading lab 4 - BFS prints the order of its pops, then rebuilds the path.

READ FIRST, RUN LATER (20 minutes)
 1. Read the function and the calls. No terminal yet.
 2. Write your answers in the PREDICTION block at the bottom.
 3. Only then run:  python week5/day04_readinglab4.py
 4. Answer in journal.md: the print of the queue pops is a distance order -
    which line of the loop guarantees that, and what would a stack do?

The grid is the same 3x3 as the drill. The wall at (1, 1) is a "#". The
parent map stores, for each cell, the cell it was first reached from; the
path is read backwards from the goal and then reversed.

Source: own snippet.
"""

from collections import deque


def bfs_trace(grid, start, goal):
    queue = deque([start])
    distance = {start: 0}
    parent = {start: None}
    while queue:
        cell = queue.popleft()
        print("pop", cell, "distance", distance[cell])
        row, col = cell
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nxt = (row + dr, col + dc)
            inside = 0 <= nxt[0] < len(grid) and 0 <= nxt[1] < len(grid[nxt[0]])
            if inside and grid[nxt[0]][nxt[1]] != "#" and nxt not in distance:
                distance[nxt] = distance[cell] + 1
                parent[nxt] = cell
                queue.append(nxt)

    path = None
    if goal in parent:
        path = []
        cell = goal
        while cell is not None:
            path.append(cell)
            cell = parent[cell]
        path.reverse()
    return distance, path


if __name__ == "__main__":
    grid = ["S..", ".#.", "..."]
    print("1) BFS from (0, 0) to (2, 2)")
    distance, path = bfs_trace(grid, (0, 0), (2, 2))
    print("2) distances:", distance)
    print("3) path:", path)
    print("4) steps:", len(path) - 1)

    print("5) goal already reached:")
    distance, path = bfs_trace(grid, (0, 0), (0, 0))
    print("6) path:", path)

    print("7) goal walled off:")
    distance, path = bfs_trace(["S#", "#G"], (0, 0), (1, 1))
    print("8) distances:", distance)
    print("9) path:", path)


'''PREDICTION - write before running.

1)
2)
3)
4)
5)
6)
7)
8)
9)

ACTUAL - paste after running.

1)
2)
3)
4)
5)
6)
7)
8)
9)


'''

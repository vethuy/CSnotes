"""Week 5 . Day 5 . DFS: go deep, mark it, and count the regions it finds.

RUN THE CHECKS:   python week5/day05_drill05.py

RULES
-----
1. Every function RETURNS its result. Nothing above the check block prints.
2. No input() in this file.
3. Do not modify the argument unless the contract says you may.
4. Look up syntax only when a name is missing; 5 minutes maximum, then ask.
5. The check block at the bottom is the acceptance test. Do not edit it.

THE POINT: BFS used a queue and found the shortest path. DFS uses a stack
(the call stack or a list) and finds everything connected to one cell before
moving on. For "how many islands" or "fill this shape" the path length does
not matter - only which cells are in the same region, and that is the visited
set doing the work, not the order.

LOAD: 1 drill, 3 functions, about 20-25 minutes. Trace one region on paper and
mark the cells in the order the stack takes them off.
"""


def count_regions(grid, ch):
    """Return how many 4-connected regions of ch the grid contains.

    A region is a maximal set of cells holding ch where each cell reaches the
    next through a side, not a corner. Other characters are background. An
    empty grid has no regions; ch must be exactly one character, otherwise
    ValueError. Must not modify grid.

    count_regions(["aa.", "a..", ".bb"], "a")  -> 1
    count_regions(["aa.", "a..", ".bb"], "b")  -> 1
    count_regions(["aa.", "a..", ".bb"], "x")  -> 0
    count_regions(["ab", "ba"], "a")           -> 2
    """
    raise NotImplementedError("count_regions")


def largest_region(grid, ch):
    """Return the size of the biggest 4-connected region of ch, or 0.

    Same grid and character rules as count_regions: side connections only,
    ch must be one character, and the grid is not modified.

    largest_region(["aa.", "a..", ".bb"], "a")  -> 3
    largest_region(["aa.", "a..", ".bb"], "b")  -> 2
    largest_region(["ab", "ba"], "a")           -> 1
    largest_region(["..."], "x")                -> 0
    """
    raise NotImplementedError("largest_region")


def flood_fill(grid, cell, new):
    """Return a NEW grid with the region at cell recoloured to new.

    The region is the 4-connected block of cells holding the same character as
    grid[cell]; every cell in it becomes new. new must be exactly one
    character and cell must be inside the grid, otherwise ValueError. The
    caller's grid must not be modified.

    flood_fill(["aa.", "a.."], (0, 0), "x")  -> ["xx.", "x.."]
    flood_fill(["ab", "ba"], (0, 0), "z")    -> ["zb", "ba"]
    flood_fill(["aa"], (0, 0), "a")          -> ["aa"]
    """
    raise NotImplementedError("flood_fill")


# --------------------------------------------------------------------------
# CHECKS - do not edit below this line
# --------------------------------------------------------------------------
if __name__ == "__main__":
    ISLANDS = ["aa.", "a..", ".bb"]

    # count_regions
    assert count_regions(ISLANDS, "a") == 1
    assert count_regions(ISLANDS, "b") == 1
    assert count_regions(ISLANDS, "x") == 0
    assert count_regions(["ab", "ba"], "a") == 2
    assert count_regions(["aaaa"], "a") == 1
    assert count_regions(["a.a.a"], "a") == 3
    assert ISLANDS == ["aa.", "a..", ".bb"], "count_regions must not modify grid"
    for bad in ("", "aa"):
        try:
            count_regions(ISLANDS, bad)
        except ValueError:
            pass
        else:
            raise AssertionError("count_regions must reject " + repr(bad))

    # largest_region
    assert largest_region(ISLANDS, "a") == 3
    assert largest_region(ISLANDS, "b") == 2
    assert largest_region(["ab", "ba"], "a") == 1
    assert largest_region(["..."], "x") == 0
    assert largest_region(["aaa", "a.a", "aaa"], "a") == 8
    assert largest_region(["a.a", ".a."], "a") == 1

    # flood_fill
    assert flood_fill(["aa.", "a.."], (0, 0), "x") == ["xx.", "x.."]
    assert flood_fill(["ab", "ba"], (0, 0), "z") == ["zb", "ba"]
    assert flood_fill(["aa"], (0, 0), "a") == ["aa"]
    assert flood_fill(["abc", "dbc"], (0, 1), "z") == ["azc", "dzc"]
    source = ["aa.", "a.."]
    assert flood_fill(source, (0, 0), "x") == ["xx.", "x.."]
    assert source == ["aa.", "a.."], "flood_fill must not modify grid"
    for bad_new in ("xy", ""):
        try:
            flood_fill(["a"], (0, 0), bad_new)
        except ValueError:
            pass
        else:
            raise AssertionError("flood_fill must reject new = " + repr(bad_new))
    try:
        flood_fill(["a"], (1, 0), "x")
    except ValueError:
        pass
    else:
        raise AssertionError("flood_fill must reject an outside cell")

    print("all drills pass")

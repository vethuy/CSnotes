"""Week 5 . Day 3 . a grid is a list of strings, and a cell has neighbours.

RUN THE CHECKS:   python week5/day03_drill03.py

RULES
-----
1. Every function RETURNS its result. Nothing above the check block prints.
2. No input() in this file.
3. Do not modify the argument unless the contract says you may.
4. Look up syntax only when a name is missing; 5 minutes maximum, then ask.
5. The check block at the bottom is the acceptance test. Do not edit it.

THE POINT: every maze, flood fill and region count in the next two days is the
same three decisions - where am I, what are my four neighbours, and have I
been here before. Settle those on a tiny grid today so the search itself is
tomorrow's only problem.

LOAD: 1 drill, 3 functions, about 20-25 minutes. Draw a 3x3 grid, mark the
neighbours of the centre, then write down their order before you type.
"""


def parse_grid(text):
    rows=text.split('\n')
    result=[]
    for i in rows:
        if i!='':
            result.append(i)
    if len(result)==0:
         raise ValueError('empty text')
    width=len(result[0])
    for j in result:
        if len(j)!=width:
            raise ValueError('must same length')
    return result
        
    """Return the grid as a list of equal-length strings of characters.

    Blank lines are ignored. Every remaining line is one row, and every row
    must have the same length; an empty grid or a ragged one raises
    ValueError. Spaces inside a row are ordinary characters. Must not modify
    text (a string is immutable anyway, but return fresh strings).

    parse_grid("ab\\ncd")           -> ["ab", "cd"]
    parse_grid("a\\nb")             -> ["a", "b"]
    parse_grid("ab\\n\\ncd")        -> ["ab", "cd"]
    parse_grid("")                 -> ValueError
    parse_grid("ab\\nc")            -> ValueError
    """
    raise NotImplementedError("parse_grid")


def find_char(grid, ch):
    if len(ch)==0 or len(ch)>1:
        raise ValueError('ch must be one character')
    result=[]
    for row_index,row_content in enumerate(grid):
        for col_index,col_content in enumerate(row_content):
            if col_content==ch:
                result.append((row_index,col_index))
    return result


    """Return every (row, col) holding ch, in reading order.

    Reading order is row 0 left to right, then row 1, and so on. An empty
    result is fine. ch must be one character - anything else is ValueError.
    Must not modify grid.

    find_char(["aba", "bab"], "a")  -> [(0, 0), (0, 2), (1, 1)]
    find_char([".."], "#")          -> []
    find_char(["xxxx"], "x")        -> [(0, 0), (0, 1), (0, 2), (0, 3)]
    """
    raise NotImplementedError("find_char")


def neighbours(grid, cell):
    if grid==[] :
        raise ValueError('not a vaild')
    result=[]
    max_rows=len(grid)
    max_col=len(grid[0])
    if not (0<=cell[0]<max_rows and 0<=cell[1]<max_col):
        raise ValueError('cell out of range')
    up=(cell[0]-1,cell[1])
    left=(cell[0],cell[1]-1)
    down=(cell[0]+1,cell[1])
    right=(cell[0],cell[1]+1)
    for nr,nc in (up,down,left,right):
        if 0<=nc<max_col and 0<=nr<max_rows:
            result.append((nr,nc))
    return result



    """Return the in-bounds neighbours of cell, in the order up, down, left, right.

    grid is a list of equal-length strings, as parse_grid returns. Only the
    four side-sharing cells count; diagonals do not. A neighbour outside the
    grid is left out. Raise ValueError when grid is empty or cell is outside
    it. Must not modify grid.

    neighbours(["abc", "def"], (0, 0))  -> [(1, 0), (0, 1)]
    neighbours(["abc", "def"], (0, 2))  -> [(1, 2), (0, 1)]
    neighbours(["abc", "def"], (1, 1))  -> [(0, 1), (1, 0), (1, 2)]
    neighbours(["abc", "def"], (1, 2))  -> [(0, 2), (1, 1)]
    """
    raise NotImplementedError("neighbours")


# --------------------------------------------------------------------------
# CHECKS - do not edit below this line
# --------------------------------------------------------------------------
if __name__ == "__main__":
    # parse_grid
    assert parse_grid("ab\ncd") == ["ab", "cd"]
    assert parse_grid("a\nb") == ["a", "b"]
    assert parse_grid("ab\n\ncd") == ["ab", "cd"]
    assert parse_grid("a") == ["a"]
    assert parse_grid("ab\n\n") == ["ab"]
    for bad in ("", "ab\nc", "a\nbc"):
        try:
            parse_grid(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("parse_grid must raise ValueError on " + repr(bad))

    # find_char
    assert find_char(["aba", "bab"], "a") == [(0, 0), (0, 2), (1, 1)]
    assert find_char([".."], "#") == []
    assert find_char(["xxxx"], "x") == [(0, 0), (0, 1), (0, 2), (0, 3)]
    assert find_char(["a", "a", "a"], "a") == [(0, 0), (1, 0), (2, 0)]
    try:
        find_char(["abc"], "ab")
    except ValueError:
        pass
    else:
        raise AssertionError("find_char must reject a two-character target")

    # neighbours
    assert neighbours(["abc", "def"], (0, 0)) == [(1, 0), (0, 1)]
    assert neighbours(["abc", "def"], (0, 2)) == [(1, 2), (0, 1)]
    assert neighbours(["abc", "def"], (1, 1)) == [(0, 1), (1, 0), (1, 2)]
    assert neighbours(["abc", "def"], (1, 2)) == [(0, 2), (1, 1)]
    assert neighbours(["ab"], (0, 0)) == [(0, 1)]
    for bad_cell in ((2, 0), (0, -1), (-1, 0), (0, 3)):
        try:
            neighbours(["abc", "def"], bad_cell)
        except ValueError:
            pass
        else:
            raise AssertionError("neighbours must reject " + repr(bad_cell))
    try:
        neighbours([], (0, 0))
    except ValueError:
        pass
    else:
        raise AssertionError("neighbours must reject an empty grid")

    print("all drills pass")

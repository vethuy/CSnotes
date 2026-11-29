"""Test break practice . 7-12 Dec 2026 - six review drills, one function a night.

RUN THE CHECKS:   python practice/test_break_practice.py

RULES
-----
1. Every function RETURNS its result. Nothing above the check block prints.
2. No input() in this file.
3. Do not modify the argument unless the contract says you may.
4. 15-20 minutes a night, timer visible. The exam is the priority.
5. The check block at the bottom is the acceptance test. Do not edit it.

WHY THIS FILE: week 5 ends on 6 Dec and week 6 starts after the exams. Six
nights, one function each, every one of them a shape you have already met -
none of it is new material. Fifteen minutes keeps the hands warm without
taking revision time.

    function 1  Mon 7 Dec   merge two sorted lists - two pointers
    function 2  Tue 8 Dec   first character that never repeats - dict + order
    function 3  Wed 9 Dec   lower bound - binary search that misses on purpose
    function 4  Thu 10 Dec  flatten nested lists - recursion down a tree
    function 5  Fri 11 Dec  balanced brackets - a list used as a stack
    function 6  Sat 12 Dec  shortest steps on a grid - BFS (the long one)

LOAD: 6 functions, 15-20 minutes each. Day 6 is Saturday's and may take 30.
Stuck 5 minutes after reading a CORE IDEA? Ask.
"""


# CORE IDEA: both lists are already sorted, so you never compare more than the
# two fronts. Take the smaller front, advance that side, and when one list runs
# out the rest of the other is already in order.
def merge_sorted(a, b):
    """Return one ascending list from two ascending lists, without sorting again.

    Duplicates stay. Neither input list may change. Do not use sorted() and do
    not concatenate then sort: this drill is the two-pointer merge itself.

    merge_sorted([1, 3], [2, 4])     -> [1, 2, 3, 4]
    merge_sorted([], [])             -> []
    merge_sorted([1, 1], [1])        -> [1, 1, 1]
    merge_sorted([5], [1, 2, 3])     -> [1, 2, 3, 5]
    merge_sorted([-2, 0], [-1, 3])   -> [-2, -1, 0, 3]
    """
    raise NotImplementedError("merge_sorted")


# CORE IDEA: one pass fills a dict of counts, a second pass asks the order
# question - the first character whose count is 1. The second pass goes over the
# TEXT, not the dict, which is what preserves "first".
def first_unique_char(text):
    """Return the first character that appears exactly once, or None.

    Case-sensitive: "A" and "a" are different characters. An empty string has
    no answer, so it returns None.

    first_unique_char("aabbc")   -> "c"
    first_unique_char("swiss")   -> "w"
    first_unique_char("abcabc")  -> None
    first_unique_char("")        -> None
    first_unique_char("Aa")      -> "A"
    """
    raise NotImplementedError("first_unique_char")


# CORE IDEA: binary search again, but the miss is the answer. The range that
# stays is the one that could still hold the first item >= target, so the
# returned index is lo - and lo may end at len(items), which is a legal answer.
# A for loop over every item passes the checks and defeats the drill.
def lower_bound(items, target):
    """Return the first index whose item is >= target, or len(items).

    items is sorted ascending. Return len(items) when every item is smaller.
    Duplicates are fine - this asks for the FIRST one that qualifies, not any.
    Use halving, not a linear scan.

    lower_bound([1, 3, 5, 7], 5)      -> 2
    lower_bound([1, 3, 5, 7], 4)      -> 2
    lower_bound([1, 3, 5, 7], 8)      -> 4
    lower_bound([1, 3, 5, 7], 0)      -> 0
    lower_bound([1, 2, 2, 2, 3], 2)   -> 1
    lower_bound([], 1)                -> 0
    """
    raise NotImplementedError("lower_bound")


# CORE IDEA: a nested list is a tree in disguise - an item is either a leaf
# (append it) or a list (ask the same question about it). The base case is the
# leaf. The for loop walks the siblings; the recursion handles the depth.
def flatten(nested):
    """Return a new flat list of every element, at any nesting depth.

    An empty list nested any number of times adds nothing. Do not change the
    argument, and do not use a helper module.

    flatten([1, [2, 3], [4, [5]]])   -> [1, 2, 3, 4, 5]
    flatten([])                      -> []
    flatten([[]])                    -> []
    flatten([[[[]]]])                -> []
    flatten([[1], 2])                -> [1, 2]
    """
    raise NotImplementedError("flatten")


# CORE IDEA: the most recent opening bracket is the one that must close next -
# that is LIFO, which is a list with append() and pop(). A closing bracket with
# nothing to pop, or the wrong one on top, is False; a stack left over at the
# end is False too.
def is_balanced(text):
    """Return True when (), [] and {} are balanced and properly nested.

    Every other character is ignored, so "(a[b]{c})" is balanced. Order
    matters: "([)]" is not balanced even though it has equal counts.

    is_balanced("(a[b]{c})")   -> True
    is_balanced("{[]}")        -> True
    is_balanced("([)]")        -> False
    is_balanced("(")           -> False
    is_balanced("}")           -> False
    is_balanced("")            -> True
    """
    raise NotImplementedError("is_balanced")


# CORE IDEA: BFS visits cells in order of distance, so the first time it reaches
# "E" is the shortest route. Queue of (row, col, steps), a seen set, and the
# four neighbours that are inside the grid and are not "#". DFS would find
# *a* path, not the shortest - that is the whole reason for the queue.
def steps_to_exit(grid):
    """Return the fewest steps from "S" to "E", or -1 when there is no route.

    grid is a list of equal-length strings. "#" is a wall, everything else is
    walkable. Exactly one "S" and one "E" are present. Moves are up/down/left/
    right, never diagonal. Number of steps = number of moves.

    steps_to_exit(["SE"])                 -> 1
    steps_to_exit(["S.E"])                -> 2
    steps_to_exit(["S#E"])                -> -1
    steps_to_exit(["S..",
                   "...",
                   "..E"])                -> 4
    steps_to_exit(["S..",
                   "###",
                   "..E"])                -> -1
    """
    raise NotImplementedError("steps_to_exit")


# --------------------------------------------------------------------------
# CHECKS - do not edit below this line
# --------------------------------------------------------------------------
if __name__ == "__main__":
    # 1. merge_sorted - Mon 7 Dec
    left = [1, 3]
    right = [2, 4]
    assert merge_sorted(left, right) == [1, 2, 3, 4]
    assert left == [1, 3] and right == [2, 4], "the inputs must not change"
    assert merge_sorted([], []) == []
    assert merge_sorted([1, 1], [1]) == [1, 1, 1]
    assert merge_sorted([5], [1, 2, 3]) == [1, 2, 3, 5]
    assert merge_sorted([], [1, 2]) == [1, 2]
    assert merge_sorted([-2, 0], [-1, 3]) == [-2, -1, 0, 3]

    # 2. first_unique_char - Tue 8 Dec
    assert first_unique_char("aabbc") == "c"
    assert first_unique_char("swiss") == "w"
    assert first_unique_char("abcabc") is None
    assert first_unique_char("") is None
    assert first_unique_char("Aa") == "A"
    assert first_unique_char("z") == "z"

    # 3. lower_bound - Wed 9 Dec
    assert lower_bound([1, 3, 5, 7], 5) == 2
    assert lower_bound([1, 3, 5, 7], 4) == 2
    assert lower_bound([1, 3, 5, 7], 8) == 4
    assert lower_bound([1, 3, 5, 7], 0) == 0
    assert lower_bound([1, 2, 2, 2, 3], 2) == 1
    assert lower_bound([2, 2], 2) == 0
    assert lower_bound([], 1) == 0

    # 4. flatten - Thu 10 Dec
    source = [1, [2, 3]]
    assert flatten([1, [2, 3], [4, [5]]]) == [1, 2, 3, 4, 5]
    assert source == [1, [2, 3]], "the argument must not change"
    assert flatten([]) == []
    assert flatten([[]]) == []
    assert flatten([[[[]]]]) == []
    assert flatten([[1], 2]) == [1, 2]

    # 5. is_balanced - Fri 11 Dec
    assert is_balanced("(a[b]{c})") is True
    assert is_balanced("{[]}") is True
    assert is_balanced("([)]") is False
    assert is_balanced("(") is False
    assert is_balanced("}") is False
    assert is_balanced("") is True
    assert is_balanced("no brackets here") is True

    # 6. steps_to_exit - Sat 12 Dec
    assert steps_to_exit(["SE"]) == 1
    assert steps_to_exit(["S.E"]) == 2
    assert steps_to_exit(["S#E"]) == -1
    assert steps_to_exit(["S..",
                          "...",
                          "..E"]) == 4
    assert steps_to_exit(["S..",
                          "###",
                          "..E"]) == -1
    assert steps_to_exit(["S.#",
                          "..#",
                          "..E"]) == 4

    print("all drills pass")

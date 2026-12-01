"""Week 5 . Day 1 . the stack: last in, first out, and why nesting needs it.

RUN THE CHECKS:   python week5/day01_drill01.py

RULES
-----
1. Every function RETURNS its result. Nothing above the check block prints.
2. No input() in this file.
3. Do not modify the argument unless the contract says you may.
4. Look up syntax only when a name is missing; 5 minutes maximum, then ask.
5. The check block at the bottom is the acceptance test. Do not edit it.

THE POINT: a counter can tell you the brackets add up; only a stack can tell
you they close in the right order. The last opener is the first one that must
be closed, so "last in, first out" is the whole algorithm, not a detail.

LOAD: 1 drill, 3 functions, about 20-25 minutes. Use a Python list as the
stack: append puts an opener on top, pop takes the newest one back off.
"""


def is_balanced(text):
    """Return True when every (), [] and {} in text is properly nested.

    Other characters are ignored. An empty string is balanced. A closer with
    nothing open, a mismatched pair, or an opener left open at the end all
    make it False. text must not be modified.

    is_balanced("")           -> True
    is_balanced("a(b)c")      -> True
    is_balanced("([{}])")     -> True
    is_balanced("([)]")       -> False
    is_balanced("(()")        -> False
    is_balanced(")(")         -> False
    """
    raise NotImplementedError("is_balanced")


def bracket_depth(text):
    """Return the maximum number of open brackets at once, or raise ValueError.

    Only (), [] and {} count; other characters are ignored. A flat "()" has
    depth 1 and "([{}])" has depth 3. Raise ValueError when text is not
    balanced - a depth number would hide the broken pair.

    bracket_depth("")          -> 0
    bracket_depth("abc")       -> 0
    bracket_depth("()")        -> 1
    bracket_depth("([{}])")    -> 3
    bracket_depth("a(b[c]d)e") -> 2
    bracket_depth("([)]")      -> ValueError
    """
    raise NotImplementedError("bracket_depth")


def first_unmatched(text):
    """Return the index of the first bracket that breaks the rule, or -1.

    A closer that cannot match the newest opener returns that closer's index.
    If every closer matched but openers remain, return the index of the
    OLDEST opener still open. Balanced text returns -1. Other characters are
    ignored, and text must not be modified.

    first_unmatched("")        -> -1
    first_unmatched("abc")     -> -1
    first_unmatched("()[]{}")  -> -1
    first_unmatched("([)]")    -> 2
    first_unmatched("a(b")     -> 1
    first_unmatched("((")      -> 0
    first_unmatched(")")       -> 0
    first_unmatched("()]")     -> 2
    """
    raise NotImplementedError("first_unmatched")


# --------------------------------------------------------------------------
# CHECKS - do not edit below this line
# --------------------------------------------------------------------------
if __name__ == "__main__":
    # is_balanced
    assert is_balanced("") is True
    assert is_balanced("abc") is True
    assert is_balanced("a(b)c") is True
    assert is_balanced("([{}])") is True
    assert is_balanced("{[()]}[]") is True
    assert is_balanced("([)]") is False
    assert is_balanced("(]") is False
    assert is_balanced("(()") is False
    assert is_balanced(")(") is False
    assert is_balanced("()]") is False

    # bracket_depth
    assert bracket_depth("") == 0
    assert bracket_depth("abc") == 0
    assert bracket_depth("()") == 1
    assert bracket_depth("([{}])") == 3
    assert bracket_depth("a(b[c]d)e") == 2
    assert bracket_depth("((()))") == 3
    for broken in ("([)]", "(()", ")"):
        try:
            bracket_depth(broken)
        except ValueError:
            pass
        else:
            raise AssertionError("bracket_depth must raise ValueError on " + broken)

    # first_unmatched
    assert first_unmatched("") == -1
    assert first_unmatched("abc") == -1
    assert first_unmatched("()[]{}") == -1
    assert first_unmatched("([)]") == 2
    assert first_unmatched("a(b") == 1
    assert first_unmatched("((") == 0
    assert first_unmatched(")") == 0
    assert first_unmatched("()]") == 2
    assert first_unmatched("({[") == 0

    print("all drills pass")

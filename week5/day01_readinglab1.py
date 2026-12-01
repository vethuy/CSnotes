"""Reading lab 1 - the counter that says balanced, and the stack that says no.

READ FIRST, RUN LATER (20 minutes)
 1. Read the two functions and the calls. No terminal yet.
 2. Write your answers in the PREDICTION block at the bottom.
 3. Only then run:  python week5/day01_readinglab1.py
 4. Answer in journal.md: which input does the counter get wrong, and what
    does the stack remember that the counter throws away?

The counter keeps one number per bracket type and adds and subtracts. The
stack keeps the openers in the order they appeared. One of them is a correct
checker and one only checks that the totals cancel out.

Source: own snippet.
"""


def counts_say_balanced(text):
    counts = {"(": 0, "[": 0, "{": 0}
    closing = {")": "(", "]": "[", "}": "{"}
    for ch in text:
        if ch in counts:
            counts[ch] += 1
        elif ch in closing:
            counts[closing[ch]] -= 1
    return all(value == 0 for value in counts.values())


def stack_says_balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


if __name__ == "__main__":
    print("1) counts ('([)]')  =", counts_say_balanced("([)]"))
    print("2) stack  ('([)]')  =", stack_says_balanced("([)]"))
    print("3) counts ('{[}]')  =", counts_say_balanced("{[}]"))
    print("4) stack  ('{[}]')  =", stack_says_balanced("{[}]"))
    print("5) counts ('((')    =", counts_say_balanced("(("))
    print("6) stack  ('((')    =", stack_says_balanced("(("))
    print("7) counts ('()')    =", counts_say_balanced("()"))
    print("8) stack  ('()')    =", stack_says_balanced("()"))


'''PREDICTION - write before running.

1)
2)
3)
4)
5)
6)
7)
8)

ACTUAL - paste after running.

1)
2)
3)
4)
5)
6)
7)
8)


'''

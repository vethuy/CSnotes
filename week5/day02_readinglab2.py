"""Reading lab 2 - a queue made of a list, and the same queue made of a deque.

READ FIRST, RUN LATER (20 minutes)
 1. Read the three functions and the calls. No terminal yet.
 2. Write your answers in the PREDICTION block at the bottom.
 3. Only then run:  python week5/day02_readinglab2.py
 4. Answer in journal.md: the two serve functions give the same list - which
    line is the one that costs O(n) on every call, and why?

`list.pop(0)` removes the front and shifts every remaining item one place
left. `deque.popleft()` removes the front and moves nothing. The trace of the
hot-potato game prints the queue after every removal, which is where you can
see the requeue-at-the-back move.

Source: own snippet.
"""

from collections import deque


def serve_with_list(names):
    queue = list(names)
    served = []
    while queue:
        served.append(queue.pop(0))
    return served


def serve_with_deque(names):
    queue = deque(names)
    served = []
    while queue:
        served.append(queue.popleft())
    return served


def hot_potato(players, steps):
    queue = deque(players)
    while len(queue) > 1:
        for _ in range(steps - 1):
            queue.append(queue.popleft())
        print("out:", queue.popleft(), "left:", list(queue))
    return queue[0]


if __name__ == "__main__":
    print("1) list  serve:", serve_with_list(["ann", "bo", "cy"]))
    print("2) deque serve:", serve_with_deque(["ann", "bo", "cy"]))
    print("3) hot potato, steps = 2")
    print("4) winner:", hot_potato(["ann", "bo", "cy"], 2))
    print("5) list after pop(0):", serve_with_list(["x", "y", "z"]))


'''PREDICTION - write before running.

1)serve_with_list(["ann", "bo", "cy"]) repeat append(queue[0]) then pop it. so it return ["ann", "bo", "cy"]
2)serve_with_deque(["ann", "bo", "cy"]) i search for some data. same answer(1) ["ann", "bo", "cy"] but list is array-based
                                        it requires to shift left len(lst) - 1 items to fill the gap.this is the reason why list.pop(0) is O(n)
3)hot potato, steps = 2" queue=["ann", "bo", "cy"]  for _ in range(1)(2 left move)  1.print("out:", 'cy' , "left:", ["ann", "bo"])
                         2.print("out:", 'ann' , "left:", ["bo"])
4)so the winner is 'bo'
5)serve_with_list(["x", "y", "z"])=["x", "y", "z"]

ACTUAL - paste after running.

1) list  serve: ['ann', 'bo', 'cy']
2) deque serve: ['ann', 'bo', 'cy']
3) hot potato, steps = 2
out: bo left: ['cy', 'ann']
out: ann left: ['cy']
4) winner: cy
5) list after pop(0): ['x', 'y', 'z']
3/5 wrong count  (1 left move not 2)

'''

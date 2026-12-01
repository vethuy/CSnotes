"""Week 5 . Day 2 . the queue: first in, first out, and the line that serves.

RUN THE CHECKS:   python week5/day02_drill02.py

RULES
-----
1. Every function RETURNS its result. Nothing above the check block prints.
2. No input() in this file.
3. Do not modify the argument unless the contract says you may.
4. Look up syntax only when a name is missing; 5 minutes maximum, then ask.
5. The check block at the bottom is the acceptance test. Do not edit it.

THE POINT: a stack serves the newest thing first; a queue serves the oldest.
A printer, a ticket line and a turn-taking game all need the same three
moves - arrive at the back, leave from the front, requeue at the back - and
`list.pop(0)` is the one move that quietly costs O(n).

LOAD: 1 drill, 3 functions, about 20-25 minutes. Work one queue on paper:
write the line after every serve, including the one that requeues.
"""
from collections import deque

def simulate_printer(jobs):
    time=0
    result=[]
    for i in jobs:
        if i[1]<=0:
            raise ValueError('reject 0 page')
        time+=i[1]
        result.append((i[0],time))
    if len(jobs)==0:
        return []
    return result

    """Return (name, finish_minute) pairs in completion order.

    jobs is a list of (name, pages) pairs, served in the order given. One page
    takes one minute and the printer finishes a job before starting the next,
    so finish times accumulate. pages must be at least 1 - anything else is a
    ValueError. The empty list returns []. Must not modify jobs.

    simulate_printer([("ann", 2), ("bo", 1)])          -> [("ann", 2), ("bo", 3)]
    simulate_printer([("a", 1)])                       -> [("a", 1)]
    simulate_printer([("a", 2), ("b", 2), ("c", 1)])   -> [("a", 2), ("b", 4), ("c", 5)]
    simulate_printer([])                               -> []
    """
    raise NotImplementedError("simulate_printer")


def hot_potato(players, steps):
    if len(players) <=0 or steps<=0:
        raise ValueError('at least 1 player/1 steps')
    queue=deque(players.copy())
    winner=''
    while winner=='':
        queue.rotate(-steps)
        if len(queue)==1:
            winner=queue[0] 
        else:  
            queue.pop()
          
    return winner



    """Return the winner of the counting-out game.

    players is a list of names standing in a circle. Starting from the first
    name, count `steps` names; the player counted on leaves the circle, the
    next player starts the next count, and the last name left wins. steps
    must be at least 1 and players must not be empty - otherwise ValueError.
    Must not modify players.

    hot_potato(["a"], 1)             -> "a"
    hot_potato(["a", "b"], 1)        -> "b"
    hot_potato(["a", "b", "c"], 2)   -> "c"
    hot_potato(["a", "b", "c"], 3)   -> "b"
    """
    


# FUNCTION INTRODUCTION: collections.deque(items) is a list with O(1) appends
# at both ends: append puts an item at the back and popleft takes the front
# one off. Use it for a queue; list.pop(0) shifts every other item left.
def round_robin(players, tickets):
    if len(players)==0 and  len(tickets)==0:
        return []
    elif (len(players)==0 or len(tickets)==0) or len(players)!=len(tickets):
        raise ValueError('not a vaild')
    queue=deque(zip(players,tickets))
    result=[]
    while len(queue)>0:
        name,left=queue.popleft()
        if left<0:
            raise ValueError('not a vaild')
        left-=1
        if left<=0:
            result.append(name)
        else:
            queue.append((name,left))
    return result

    """Return player names in the order their tickets run out.

    players and tickets are parallel lists of the same length. Each round
    serves one player (in order), spending one ticket; a player with tickets
    left goes to the back of the line, a player at 0 finishes. tickets must
    be non-negative. Mismatched lengths, negatives, or an empty pair of lists
    with one side non-empty are ValueError; ([], []) returns []. Must not
    modify either argument.

    round_robin(["a", "b"], [2, 1])          -> ["b", "a"]
    round_robin(["a", "b"], [1, 1])          -> ["a", "b"]
    round_robin(["a", "b", "c"], [1, 2, 1])  -> ["a", "c", "b"]
    round_robin([], [])                      -> []
    """
    raise NotImplementedError("round_robin")


# --------------------------------------------------------------------------
# CHECKS - do not edit below this line
# --------------------------------------------------------------------------
if __name__ == "__main__":
    # simulate_printer
    assert simulate_printer([("ann", 2), ("bo", 1)]) == [("ann", 2), ("bo", 3)]
    assert simulate_printer([("a", 1)]) == [("a", 1)]
    assert simulate_printer([("a", 2), ("b", 2), ("c", 1)]) == [
        ("a", 2),
        ("b", 4),
        ("c", 5),
    ]
    assert simulate_printer([]) == []
    jobs = [("x", 1), ("y", 2)]
    assert simulate_printer(jobs) == [("x", 1), ("y", 3)]
    assert jobs == [("x", 1), ("y", 2)], "simulate_printer must not modify jobs"
    try:
        simulate_printer([("a", 0)])
    except ValueError:
        pass
    else:
        raise AssertionError("simulate_printer must reject 0 pages")

    # hot_potato
    assert hot_potato(["a"], 1) == "a"
    assert hot_potato(["a", "b"], 1) == "b"
    assert hot_potato(["a", "b", "c"], 2) == "c"
    assert hot_potato(["a", "b", "c"], 3) == "b"
    players = ["a", "b", "c"]
    assert hot_potato(players, 2) == "c"
    assert players == ["a", "b", "c"], "hot_potato must not modify players"
    for bad_players, bad_steps in (([], 1), (["a"], 0)):
        try:
            hot_potato(bad_players, bad_steps)
        except ValueError:
            pass
        else:
            raise AssertionError("hot_potato must raise ValueError")

    # round_robin
    assert round_robin([], []) == []
    assert round_robin(["a", "b"], [2, 1]) == ["b", "a"]
    assert round_robin(["a", "b"], [1, 1]) == ["a", "b"]
    assert round_robin(["a", "b", "c"], [1, 2, 1]) == ["a", "c", "b"]
    names = ["a", "b"]
    counts = [1, 1]
    assert round_robin(names, counts) == ["a", "b"]
    assert names == ["a", "b"] and counts == [1, 1], "round_robin must not modify"
    for bad_names, bad_counts in (
        (["a"], []),
        (["a", "b"], [1]),
        ([], [1]),
        (["a"], [-1]),
    ):
        try:
            round_robin(bad_names, bad_counts)
        except ValueError:
            pass
        else:
            raise AssertionError("round_robin must raise ValueError")

    print("all drills pass")

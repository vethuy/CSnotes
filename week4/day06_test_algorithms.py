"""Week 4 . Weekend project . twelve tests, twelve edge cases.

RUN THE TESTS:   python -m pytest week4/day06_test_algorithms.py -v

Run it from the CSnotes folder. Every test starts as `raise NotImplementedError`,
so the first run says 12 failed. Replace that one line with asserts until the
report says 12 passed. Do not rename a test, do not delete one, and do not
weaken `day06_algorithms.py` to make a test easier - the docstring is the
claim, and the code either keeps it or does not.

The tests are the four algorithms' contracts cut into pieces:

    empty list, one item, duplicates, target absent, caller's list unchanged

If a test fails, read the assert pytest points at, then the algorithm it calls.
`-x` stops at the first failure.
"""

from day06_algorithms import (
    binary_search,
    bubble_sort,
    insertion_sort,
    linear_search,
)


def test_linear_search_finds_first_match():
    assert linear_search([8,4,5,3,2,1,7],7)==6
    assert linear_search([3,3,3,2,2,1],2)==3
    """[2, 2, 3] searched for 2 -> 0, and [3, 1, 2] searched for 3 -> 0."""


def test_linear_search_missing_returns_minus_one():
    assert linear_search([4,7,5],9)==-1
    assert linear_search([],5)==-1
    """[4, 1, 7] searched for 5 -> -1, and [] searched for 9 -> -1."""


def test_linear_search_leaves_the_list_alone():
    items=[3,2,1,4]
    assert linear_search(items,1)==2
    assert items==[3,2,1,4]
    """Pass [3, 1, 2], search for 1, then the list still equals [3, 1, 2]."""


def test_binary_search_finds_a_match():
    assert binary_search([1,2,3,4,5],4)==3
    assert binary_search([1,3,5,7,9],7)==3
    """[1, 3, 5, 7] searched for 7 -> 3, and for 1 -> 0."""


def test_binary_search_missing_returns_minus_one():
    assert binary_search([1,3,5,7],4)==-1
    assert binary_search([],3)==-1
    """[1, 3, 5, 7] searched for 4 -> -1, and [] searched for 1 -> -1."""


def test_binary_search_one_item():
    assert binary_search([2],2)==0
    assert binary_search([2],1)==-1
    """[2] searched for 2 -> 0, and [2] searched for 1 -> -1."""


def test_binary_search_duplicates_return_a_real_index():
    items=[1,1,2,3,4,4,5]
    assert items[binary_search(items,4)]==4
    """On [1, 2, 2, 3] the answer must be 1 or 2, and items[answer] must be 2."""


def test_bubble_sort_sorts():
    assert bubble_sort([4,8,5,2,6,7])==[2,4,5,6,7,8]
    """[3, 1, 2] -> [1, 2, 3] and [3, 2, 1] -> [1, 2, 3]."""


def test_bubble_sort_empty_and_one_item():
    assert bubble_sort([])==[]
    assert bubble_sort([5])==[5]
    """[] -> [] and [5] -> [5]."""


def test_bubble_sort_returns_a_new_list():
    items=[2,1,2,1]
    assert bubble_sort(items)==[1,1,2,2]
    assert items==[2,1,2,1]
    """Sort [2, 1, 2]; the result is [1, 2, 2], the argument is still [2, 1, 2]."""


def test_insertion_sort_sorts():
    assert insertion_sort([4,5,3,7,2])==[2,3,4,5,7]
    assert insertion_sort([3,2,4,3,4])==[2,3,3,4,4]
    """[4, 2, 5, 1] -> [1, 2, 4, 5] and [2, 2, 1] -> [1, 2, 2]."""


def test_insertion_sort_returns_a_new_list():
    items=[4,6,2,4]
    assert insertion_sort(items)==[2,4,4,6]
    assert items==[4,6,2,4]
    """Sort [3, 1, 2]; the result is [1, 2, 3], the argument is still [3, 1, 2]."""

import itertools, functools, operator
from functools import reduce
from collections import Counter, defaultdict
import operator
import math

ex1 = """#...#
.....
.....
.....
#...#"""
ans1 = 1

ex2 = \
"""\
.#...
....#
.....
#....
...#."""
ans2 = 1

ex3 = """..#..
.....
#...#
.....
..#.."""
ans3 = 1

ex4 = """....#..
.......
#......
.......
......#
.......
..#....
"""
ans4 = 1

ex5 = \
"""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""

ex6 = \
"""..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

ex7 = """#.###
.##.#
##.##
.#.#.
.##.#"""

ex8 = """#######
#######
#######
#######
#######
#######
#######"""

def read_trees(inp):
    tree_set = set()
    for row, line in enumerate(inp.splitlines()):
        for col, ch in enumerate(line):
            if ch == "#":
                tree_set.add((col, row))
    return tree_set

def count_squares(tree_set):
    count = 0
    for this, that in itertools.product(tree_set, tree_set):
        if this == that: continue
        (this_col, this_row), (that_col, that_row)  = this, that

        # Every box has 4 equal sides. Need to avoid counting boxes multiple times. Only
        # one side of every box should be eligible for the check.
        #
        # Let's pick the side that goes right, or right/down.
        #
        # Alternatively, it is possible to count every box 4 times, and divide the result
        # by 4.

        if this_row >= that_row:
            continue
        if this_col > that_col:
            continue

        col_diff = that_col - this_col
        row_diff = that_row - this_row

        two = that_col - row_diff, that_row + col_diff
        if two not in tree_set: continue

        three = two[0] - col_diff, two[1] - row_diff
        if three not in tree_set: continue

        count += 1

    return count

assert(count_squares(read_trees(ex1)) == 1)
assert(count_squares(read_trees(ex2)) == 1)
assert(count_squares(read_trees(ex3)) == 1)
assert(count_squares(read_trees(ex4)) == 1)

assert(count_squares(read_trees(ex5)) == 6)
assert(count_squares(read_trees(ex6)) == 6)

assert(count_squares(read_trees(ex7)) == 5)
assert(count_squares(read_trees(ex8)) == 196)

assert(count_squares(read_trees(open("input.txt", "r").read().strip())) == 2529)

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
    for this_col, this_row in tree_set:
        for that_col, that_row in tree_set:
            if this_row == that_row and this_col == that_col:
                continue

            if that_row <= this_row:
                continue

            if that_col < this_col:
                continue

            col_diff = that_col - this_col
            row_diff = that_row - this_row

            one = this_col + col_diff, this_row + row_diff
            if one not in tree_set: continue

            two = one[0] - row_diff, one[1] + col_diff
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

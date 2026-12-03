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

ex2 = """.#..#
.....
.....
.#..#
....."""
ans2 = 1

ex3 = """.....
.##..
.##..
.....
#.###"""
ans3 = 1

ex4 = """.##.#
##.##
.#.#.
.##.#"""
ans4 = 1

ex5 = \
"""#..#
.##.
.##.
#..#"""

ex6 ="""#...#
.....
..#.#
.....
#.#.#"""

ex7 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""

ex8 = """.##..
.##.#
.....
#.##.
..##."""

ex9 = """#.#.#
.....
#.#.#
.....
#.#.#"""

ex10 = """#####
#####
#####
#####
#####"""

def read_trees(inp):
    # print(inp)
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

            if that_row != this_row:
                continue

            if that_col <= this_col:
                continue

            # print("check:")
            # print(this_row, this_col)
            # print(that_row, that_col)

            diff = that_col - this_col

            right = this_col + diff, this_row
            bottom = this_col, this_row + diff
            bottom_right = this_col + diff, this_row + diff

            if bottom in tree_set and bottom_right in tree_set:
                count += 1

    return count

assert(count_squares(read_trees(ex1)) == 1)
assert(count_squares(read_trees(ex2)) == 1)
assert(count_squares(read_trees(ex3)) == 1)
assert(count_squares(read_trees(ex4)) == 1)

assert(count_squares(read_trees(ex5)) == 2)
assert(count_squares(read_trees(ex6)) == 2)
assert(count_squares(read_trees(ex7)) == 2)
assert(count_squares(read_trees(ex8)) == 2)

assert(count_squares(read_trees(ex9)) == 5)
assert(count_squares(read_trees(ex10)) == 30)


assert(count_squares(read_trees(open("input.txt", "r").read().strip())) == 408)

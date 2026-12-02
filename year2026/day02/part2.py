import itertools, functools, operator
from functools import reduce
from collections import Counter, defaultdict
import operator
import math


ex1 = "rybryb"
ans1 = 32

ex2 = "vrvbvg"
ans2 = 33

ex3 = "groovyyoyo"
ans3 = 55

ex4 = "roygbvroygbvroygbv"
ans4 = 103


PATTERN = "roygbv"
ORDER  = {"r": 0, "o": 5, "y":4, "g": 3, "b": 2, "v":1, }

def walk(program):
    steps = 0
    for c in program:
        steps += 1
        while c != PATTERN[steps % len(PATTERN)]:
            steps += 1
    return steps

def optim(inp):
    return sorted(inp, key=ORDER.get)

assert walk(optim(ex1)) == ans1
assert walk(optim(ex2)) == ans2
assert walk(optim(ex3)) == ans3
assert walk(optim(ex4)) == ans4
assert walk(optim(open("input.txt", "r").read().strip())) == 6241

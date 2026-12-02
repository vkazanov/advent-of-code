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
PATTERN_ORDER  = {"r": 0}
for i, c in enumerate(PATTERN[1:], start=1):
    PATTERN_ORDER[c] = len(PATTERN) - i

def walk(program):
    this = 0
    for c in program:
        print(c)
        this += 1
        while c != PATTERN[this % len(PATTERN)]:
            this += 1
    return this

def optim(inp):
    return sorted(inp, key=lambda c: PATTERN_ORDER[c])

assert walk(optim(ex1)) == ans1
assert walk(optim(ex2)) == ans2
assert walk(optim(ex3)) == ans3
assert walk(optim(ex4)) == ans4
assert walk(optim(open("input.txt", "r").read().strip())) == 6241

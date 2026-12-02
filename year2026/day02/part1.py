import itertools, functools, operator
from functools import reduce
from collections import Counter, defaultdict
import operator
import math


ex1 = "obbvb"
ex2 = "roygbv"
ex3 = "vbgyor"
ex4 = "vvvvvv"

ans1 = 16
ans2 = 11
ans3 = 30
ans4 = 35

PATTERN = "roygbv"
def walk(program):
    this = 0
    for c in program:
        print(c)
        this += 1
        while c != PATTERN[this % len(PATTERN)]:
            print("this:", PATTERN[this % len(PATTERN)], c)
            this += 1
    return this

assert walk(ex1) == ans1
assert walk(ex2) == ans2
assert walk(ex3) == ans3

print(walk(open("input.txt", "r").read().strip()))

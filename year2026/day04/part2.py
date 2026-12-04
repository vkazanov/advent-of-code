import itertools, functools, operator
from functools import reduce
from collections import Counter, defaultdict
import operator
import math

def count(inp):
    for pref_len in range(1, len(inp) + 1):
        for pref_i in range(pref_len):
            chars = "".join(c for c in inp[pref_i::pref_len] if c != '?')
            if len(Counter(chars))  > 1:
                break
        else:
            return pref_len


line = "".join(l.strip() for l in open("input.txt", "r").readlines())
assert(count(line) == 1749)

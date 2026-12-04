import itertools, functools, operator
from functools import reduce
from collections import Counter, defaultdict
import operator
import math

def count(inp):
    for l in range(1, len(inp) + 1):
        prefix = inp[:l]
        for pref_i, pref_c in enumerate(prefix):
            sub_chars = inp[pref_i::len(prefix)]
            sub_chars_counts = Counter(sub_chars)
            if len(sub_chars_counts.items())  == 1:
                continue
            elif len(sub_chars_counts.items()) == 2 and '?' in sub_chars_counts:
                continue
            else:
                break
        else:
            return len(prefix)


line = "".join(l.strip() for l in open("input.txt", "r").readlines())
assert(count(line) == 1749)

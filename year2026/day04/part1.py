import itertools, functools, operator
from functools import reduce
from collections import Counter, defaultdict
import operator
import math

ex = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
ans = 16

def count(inp):
    for pref_len in range(1, len(inp) + 1):
        for pref_i in range(pref_len):
            chars = "".join(c for c in inp[pref_i::pref_len] if c != '?')
            if len(Counter(chars))  > 1:
                break
        else:
            return pref_len

assert(sum(count(s) for s in ex.splitlines()) == ans)
assert(sum(count(s.strip()) for s in open("input.txt", "r").readlines()) == 7862)

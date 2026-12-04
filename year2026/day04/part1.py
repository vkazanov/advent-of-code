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

assert(sum(count(s) for s in ex.splitlines()) == 16)
assert(count("??b?????") == 1)
assert(count("??") == 1)
assert(count("???") == 1)
assert(count("ygr") == 3)
assert(count("??g?o") == 3)
assert(count("?r") == 1)
assert(count("??bg?v??") == 4)
assert(count("r???r??") == 1)
assert(count("???rrv") == 3)
assert(count("rob?????") == 3)

assert(sum(count(s.strip()) for s in open("input.txt", "r").readlines()) == 7862)

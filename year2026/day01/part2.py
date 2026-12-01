import itertools, functools, operator
from functools import reduce
from collections import Counter

ex = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

ex_ans = 193050

def count(input):
    vals = [int(v) for v, _ in Counter(input).most_common()[-3:]]
    return reduce(operator.mul, vals)

assert count(ex.strip().split("\n")) == ex_ans
assert count(open("input.txt", "r").read().strip().split("\n")) == 100606968

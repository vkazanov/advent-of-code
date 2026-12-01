import collections, itertools, functools, operator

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

ex_ans = 186276

def count(input):
    vals = [int(v) for v, _ in collections.Counter(input).most_common(3)]
    return functools.reduce(operator.mul, vals)

assert count(ex.strip().split("\n")) == ex_ans
assert count(open("input.txt", "r").read().strip().split("\n")) == 273992372

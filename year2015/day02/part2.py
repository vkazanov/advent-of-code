import functools
import operator

def surface(l, w, h):
    s = 2*l*w + 2*w*h + 2*h*l
    s += functools.reduce(operator.mul, sorted([l, w, h])[:2])
    return s

assert(surface(2,3,4) == 58)
assert(surface(1,1,10) == 43)
assert(surface(1,19,6) == 284)

acc = 0
for line in open("input.txt", "r").readlines():
    l, w, h = map(int, line.strip().split("x"))
    s = surface(l,w,h)
    print(l, w, h, " to ", s)
    acc += s
assert(acc == 1588178)

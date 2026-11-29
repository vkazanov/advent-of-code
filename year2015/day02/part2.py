import functools
import operator

def ribbon(l, w, h):
    s = 2*l*w + 2*w*h + 2*h*l

    s1, s2, s3 = sorted([l, w, h])
    return 2*s1 + 2*s2 + s1*s2*s3

assert(ribbon(2,3,4) == 34)
assert(ribbon(1,1,10) == 14)

acc = 0
for line in open("input.txt", "r").readlines():
    l, w, h = map(int, line.strip().split("x"))
    s = ribbon(l,w,h)
    print(l, w, h, " to ", s)
    acc += s

assert(acc == 3783758)

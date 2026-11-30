import functools
import operator

ex1 = "^v"
ans1 = 3

ex2 = "^>v<"
ans2 = 3

ex3 = "^v^v^v^v^v"
ans3 = 11

def main(inp):
    assert len(inp) % 2 == 0
    left = list(c for i, c in enumerate(inp) if i % 2 == 0)
    right = list(c for i, c in enumerate(inp) if i % 2 == 1)
    return len(walk(left).union(walk(right)))

diff = {
    "^": (0, -1),
    "v": (0, 1),
    "<": (-1, 0),
    ">": (1, 0)
}

def walk(path):
    x, y = (0, 0)
    houses = {(x, y)}
    for c in path:
        diff_x, diff_y = diff.get(c)
        x += diff_x
        y += diff_y
        houses.add((x, y))
    return houses

assert main(ex1) == ans1
assert main(ex2) == ans2
assert main(ex3) == ans3

assert main(open("input.txt", "r").read().strip()) == 2631

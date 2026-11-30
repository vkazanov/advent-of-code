import functools
import operator

ex1 = ">"
ans1 = 2

ex2 = "^>v<"
ans2 = 4

ex3 = "^v^v^v^v^v"
ans3 = 2

def main(i):
    pos = 0, 0
    houses = set()
    houses.add(pos)
    for c in i.strip():
        x, y = pos
        match c:
            case "^": y -= 1
            case "v": y += 1
            case "<": x -= 1
            case ">": x += 1
            case _: raise Exception("Error: " + c)
        pos = x, y
        houses.add(pos)
    return len(houses)

assert main(ex1) == ans1
assert main(ex2) == ans2
assert main(ex3) == ans3

assert main(open("input.txt", "r").read().strip()) == 2572

"""Helpers for Advent of Code solutions.

Coordinates are screen-style: x grows to the right (column), y grows
downwards (row). A grid cell at line `y`, character `x` is `Vec(x, y)`.

Typical start of a grid puzzle:

    g = parse_grid(open("input.txt").read())
    start = find_one(g, "S")
    dist = bfs([start], lambda p: [n for n in grid_neighbours(g, p) if g[n] != "#"])

Direction constants N/E/S/W (also UP/RIGHT/DOWN/LEFT), NE/SE/SW/NW,
DIRS4, DIRS8 (both clockwise from north) and ARROWS. North is negative y:

>>> Vec(3, 3) + N, Vec(3, 3) + SE
(Vec(3, 2), Vec(4, 4))
>>> [ARROWS[c] for c in "^>v<"]           # parse arrow instructions
[Vec(0, -1), Vec(1, 0), Vec(0, 1), Vec(-1, 0)]
>>> DIRS4[(DIRS4.index(E) + 1) % 4]      # same as E.turn_right()
Vec(0, 1)
>>> [Vec(0, 0) + d for d in DIRS8][:3]
[Vec(0, -1), Vec(1, -1), Vec(1, 0)]

Run all examples with: python3 -m doctest util.py
"""

import heapq
import re
from collections import deque
from collections.abc import Callable, Hashable, Iterable


# ---------------------------------------------------------------------------
# Input parsing
# ---------------------------------------------------------------------------

def ints(s: str) -> list[int]:
    """All integers in a string, including negative ones.

    >>> ints("p=3,-4 v=1,2")
    [3, -4, 1, 2]
    >>> [ints(line) for line in "x=1, y=-2\\nx=30, y=4".splitlines()]
    [[1, -2], [30, 4]]

    Careful with ranges: the dash is read as a minus sign.
    >>> ints("5-12")
    [5, -12]
    >>> [abs(n) for n in ints("5-12")]
    [5, 12]
    """
    return [int(m) for m in re.findall(r"-?\d+", s)]


def blocks(text: str) -> list[str]:
    """Split input into sections separated by blank lines.

    >>> rules, updates = blocks("47|53\\n97|13\\n\\n75,47,61\\n97,61,53\\n")
    >>> rules.splitlines()
    ['47|53', '97|13']
    >>> [ints(u) for u in updates.splitlines()]
    [[75, 47, 61], [97, 61, 53]]
    """
    return text.strip("\n").split("\n\n")


class Vec(tuple):
    """Immutable, hashable integer vector of any dimension.

    A tuple subclass, so it unpacks (`x, y = v`), compares, sorts and
    hashes like a tuple and works as a dict key.

    Construction, from separate values or from any iterable:
    >>> Vec(1, 2), Vec((1, 2)), Vec(int(c) for c in "34")
    (Vec(1, 2), Vec(1, 2), Vec(3, 4))
    >>> Vec(1, 2) == (1, 2)            # interchangeable with plain tuples
    True
    >>> x, y = Vec(3, 4); x, y
    (3, 4)

    Components; col/row are the grid names for x/y:
    >>> v = Vec(3, 4)
    >>> v.x, v.y, v.col, v.row, Vec(1, 2, 3).z
    (3, 4, 3, 4, 3)

    Arithmetic works with Vecs and plain tuples on either side:
    >>> Vec(1, 2) + Vec(10, 20), Vec(1, 2) + (1, 1), (1, 1) + Vec(1, 2)
    (Vec(11, 22), Vec(2, 3), Vec(2, 3))
    >>> Vec(5, 5) - (1, 2), (0, 0) - Vec(1, 2), -Vec(1, -2)
    (Vec(4, 3), Vec(-1, -2), Vec(-1, 2))
    >>> Vec(1, 2) * 3, 3 * Vec(1, 2), Vec(7, -7) // 2, abs(Vec(-3, 4))
    (Vec(3, 6), Vec(3, 6), Vec(3, -4), Vec(3, 4))

    Walking n steps in a direction:
    >>> Vec(0, 0) + E * 5
    Vec(5, 0)

    Note: tuple's own `+` would concatenate, Vec's adds elementwise; mixing
    vectors of different lengths raises ValueError.
    """

    __slots__ = ()

    def __new__(cls, *values):
        # Accept both Vec(1, 2) and Vec((1, 2)) / Vec(generator).
        if len(values) == 1 and isinstance(values[0], Iterable):
            values = values[0]
        return super().__new__(cls, values)

    def __repr__(self):
        return f"Vec{tuple.__repr__(self)}"

    @property
    def x(self):
        return self[0]

    @property
    def y(self):
        return self[1]

    @property
    def z(self):
        return self[2]

    # grid aliases: col == x, row == y
    @property
    def col(self):
        return self[0]

    @property
    def row(self):
        return self[1]

    # arithmetic
    def __add__(self, other):
        return Vec(a + b for a, b in zip(self, other, strict=True))

    __radd__ = __add__

    def __sub__(self, other):
        return Vec(a - b for a, b in zip(self, other, strict=True))

    def __rsub__(self, other):
        return Vec(b - a for a, b in zip(self, other, strict=True))

    def __neg__(self):
        return Vec(-a for a in self)

    def __mul__(self, k):
        return Vec(a * k for a in self)

    __rmul__ = __mul__

    def __floordiv__(self, k):
        return Vec(a // k for a in self)

    def __mod__(self, other):
        """Elementwise modulo by a scalar or a vector (handy for wrapping).

        Wrap a position on a torus-shaped 11x7 grid:
        >>> Vec(-1, 9) % Vec(11, 7)
        Vec(10, 2)
        >>> Vec(13, 5) % 4
        Vec(1, 1)
        """
        if isinstance(other, tuple):
            return Vec(a % m for a, m in zip(self, other, strict=True))
        return Vec(a % other for a in self)

    def __abs__(self):
        return Vec(abs(a) for a in self)

    # metrics
    def manhattan(self, other=None):
        """Manhattan (taxicab) distance to `other`, or from the origin.

        Number of 4-directional steps between two points on an open grid:
        >>> Vec(1, 1).manhattan(Vec(4, -3))
        7
        >>> Vec(3, -4).manhattan()
        7
        """
        d = self if other is None else self - other
        return sum(abs(a) for a in d)

    def chebyshev(self, other=None):
        """Chebyshev distance: number of 8-directional (king) moves.

        >>> Vec(1, 1).chebyshev(Vec(4, -3))
        4
        >>> Vec(3, -4).chebyshev()
        4
        """
        d = self if other is None else self - other
        return max(abs(a) for a in d)

    def sign(self):
        """Each component reduced to -1, 0 or 1.

        A tail following a head one step at a time:
        >>> head, tail = Vec(4, 2), Vec(1, 1)
        >>> tail + (head - tail).sign()
        Vec(2, 2)
        """
        return Vec((a > 0) - (a < 0) for a in self)

    # 2D helpers (screen coordinates, y down)
    def up(self, n=1):
        """Move `n` cells up (y decreases). Same as `self + N * n`.

        >>> Vec(2, 2).up(), Vec(2, 2).up(2)
        (Vec(2, 1), Vec(2, 0))
        """
        return Vec(self[0], self[1] - n)

    def down(self, n=1):
        """Move `n` cells down (y increases).

        >>> Vec(2, 2).down(), Vec(2, 2).down(2)
        (Vec(2, 3), Vec(2, 4))
        """
        return Vec(self[0], self[1] + n)

    def left(self, n=1):
        """Move `n` cells left (x decreases).

        >>> Vec(2, 2).left(), Vec(2, 2).left(2)
        (Vec(1, 2), Vec(0, 2))
        """
        return Vec(self[0] - n, self[1])

    def right(self, n=1):
        """Move `n` cells right (x increases).

        >>> Vec(2, 2).right(), Vec(2, 2).right(2)
        (Vec(3, 2), Vec(4, 2))
        """
        return Vec(self[0] + n, self[1])

    def turn_right(self):
        """Rotate a direction 90 degrees clockwise (as seen on screen).

        >>> N.turn_right() == E, E.turn_right() == S, Vec(2, -1).turn_right()
        (True, True, Vec(1, 2))

        A guard turning right when blocked:
            if g.get(pos + d) == "#":
                d = d.turn_right()
        """
        x, y = self
        return Vec(-y, x)

    def turn_left(self):
        """Rotate a direction 90 degrees counter-clockwise (as seen on screen).

        >>> N.turn_left() == W, W.turn_left() == S
        (True, True)
        """
        x, y = self
        return Vec(y, -x)

    def neighbours4(self):
        """The 4 orthogonal neighbours, clockwise from north. No bounds check;
        see `grid_neighbours` for that.

        >>> Vec(0, 0).neighbours4()
        [Vec(0, -1), Vec(1, 0), Vec(0, 1), Vec(-1, 0)]
        """
        return [self + d for d in DIRS4]

    def neighbours8(self):
        """All 8 surrounding cells, clockwise from north. No bounds check.

        Count adjacent "@" cells:
        >>> g = parse_grid("@@.\\n.@.\\n..@")
        >>> sum(g.get(n) == "@" for n in Vec(1, 1).neighbours8())
        3
        """
        return [self + d for d in DIRS8]


# Directions (examples in the module docstring).
ORIGIN = Vec(0, 0)
UP = N = Vec(0, -1)
DOWN = S = Vec(0, 1)
LEFT = W = Vec(-1, 0)
RIGHT = E = Vec(1, 0)
NE = N + E
NW = N + W
SE = S + E
SW = S + W

DIRS4 = (N, E, S, W)  # clockwise from north
DIRS8 = (N, NE, E, SE, S, SW, W, NW)  # clockwise from north
ARROWS = {"^": N, ">": E, "v": S, "<": W}


def parse_grid(
    text: str | Iterable[str],
    convert: Callable[[str], object] | None = None,
    skip: str = "",
) -> dict[Vec, object]:
    """Parse a character grid into {Vec(x, y): value}.

    text    -- the whole input as a string, or an iterable of lines.
    convert -- optional per-character conversion, e.g. `int` or
               `lambda ch: ch == "#"`.
    skip    -- characters to leave out of the dict entirely, e.g. "."
               for sparse grids where only walls/objects matter.

    >>> g = parse_grid("#.\\n.S")
    >>> g[Vec(0, 0)], g[Vec(1, 1)], len(g)
    ('#', 'S', 4)

    Digit grids:
    >>> parse_grid("12\\n34", int)[Vec(1, 1)]
    4

    Booleans, e.g. "is this a wall":
    >>> walls = parse_grid("#.\\n.#", lambda ch: ch == "#")
    >>> [p for p, wall in walls.items() if wall]
    [Vec(0, 0), Vec(1, 1)]

    Sparse grids, keeping only the interesting cells:
    >>> parse_grid("#..\\n..#", skip=".")
    {Vec(0, 0): '#', Vec(2, 1): '#'}

    Membership doubles as a bounds check on a dense grid:
    >>> Vec(5, 5) in g
    False
    """
    lines = text.splitlines() if isinstance(text, str) else text
    grid = {}
    for y, line in enumerate(lines):
        for x, ch in enumerate(line.rstrip("\n")):
            if ch in skip:
                continue
            grid[Vec(x, y)] = convert(ch) if convert else ch
    return grid


def find(grid: dict, value) -> list[Vec]:
    """All positions holding `value`, in reading order (row by row).

    >>> g = parse_grid("a.a\\n.a.")
    >>> find(g, "a")
    [Vec(0, 0), Vec(2, 0), Vec(1, 1)]
    >>> find(g, "z")
    []
    """
    return sorted((p for p, v in grid.items() if v == value), key=lambda p: (p[1], p[0]))


def find_one(grid: dict, value) -> Vec:
    """The single position holding `value` (e.g. the "S" start marker).

    Raises ValueError if there are none or several.
    >>> g = parse_grid("#S#\\n#.E")
    >>> find_one(g, "S"), find_one(g, "E")
    (Vec(1, 0), Vec(2, 1))

    Often followed by clearing the marker:
        start = find_one(g, "S"); g[start] = "."
    """
    (pos,) = find(grid, value)
    return pos


def bounds(grid: dict) -> tuple[Vec, Vec]:
    """Inclusive (min, max) corners of the grid's keys.

    >>> bounds(parse_grid("abc\\ndef"))
    (Vec(0, 0), Vec(2, 1))

    Works for sparse grids, including negative coordinates:
    >>> lo, hi = bounds({Vec(-2, 5): "#", Vec(3, -1): "#"})
    >>> lo, hi
    (Vec(-2, -1), Vec(3, 5))
    >>> width, height = hi - lo + (1, 1)
    >>> width, height
    (6, 7)
    """
    xs = [p[0] for p in grid]
    ys = [p[1] for p in grid]
    return Vec(min(xs), min(ys)), Vec(max(xs), max(ys))


def render(grid: dict, default=".", fmt: Callable[[object], str] = str) -> str:
    """Draw the grid back as text; missing cells are shown as `default`.

    >>> print(render({Vec(0, 0): "#", Vec(2, 1): "#"}))
    #..
    ..#

    Mark a path on a copy of the grid:
    >>> g = parse_grid("...\\n...")
    >>> print(render(g | {p: "O" for p in [Vec(0, 0), Vec(1, 0), Vec(1, 1)]}))
    OO.
    .O.

    Use `fmt` for non-character values:
    >>> print(render({Vec(0, 0): True, Vec(1, 0): False},
    ...              fmt=lambda v: "#" if v else "."))
    #.
    """
    lo, hi = bounds(grid)
    return "\n".join(
        "".join(fmt(grid[p]) if (p := Vec(x, y)) in grid else default
                for x in range(lo.x, hi.x + 1))
        for y in range(lo.y, hi.y + 1)
    )


def grid_neighbours(grid: dict, pos: Vec, dirs=DIRS4) -> list[Vec]:
    """Neighbours of `pos` that are present in the grid (i.e. in bounds).

    >>> g = parse_grid("ab\\ncd")
    >>> grid_neighbours(g, Vec(0, 0))
    [Vec(1, 0), Vec(0, 1)]
    >>> len(grid_neighbours(g, Vec(0, 0), DIRS8))
    3

    Combine with a filter for walls:
        [n for n in grid_neighbours(g, p) if g[n] != "#"]
    """
    return [n for d in dirs if (n := pos + d) in grid]


# ---------------------------------------------------------------------------
# Search
# ---------------------------------------------------------------------------

def bfs(
    starts: Iterable[Hashable],
    neighbours: Callable[[Hashable], Iterable[Hashable]],
    goal: Callable[[Hashable], bool] | None = None,
) -> dict[Hashable, int]:
    """Breadth-first search; returns {state: steps from start}.

    `starts` is a list of start states: [start] for the usual case, or
    several for a multi-source search. With `goal`, stops as soon as a
    state satisfying it is reached; that state is the last key in the
    result.

    >>> g = parse_grid("S.#\\n.##\\n..E")
    >>> step = lambda p: [n for n in grid_neighbours(g, p) if g[n] != "#"]
    >>> dist = bfs([find_one(g, "S")], step)
    >>> dist[find_one(g, "E")]
    4
    >>> len(dist)                      # flood fill: reachable cell count
    6

    Early exit on a goal:
        dist = bfs([start], step, goal=lambda p: g[p] == "E")
        end, steps = list(dist.items())[-1]
    """
    starts = list(starts)
    dist = {s: 0 for s in starts}
    queue = deque(starts)
    while queue:
        cur = queue.popleft()
        if goal and goal(cur):
            # Move the goal to the end so callers can find it easily.
            dist[cur] = dist.pop(cur)
            return dist
        for nxt in neighbours(cur):
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                queue.append(nxt)
    return dist


def dijkstra(
    starts: Iterable[Hashable],
    neighbours: Callable[[Hashable], Iterable[tuple[Hashable, int]]],
    goal: Callable[[Hashable], bool] | None = None,
) -> tuple[int | None, dict[Hashable, int]]:
    """Shortest weighted paths; returns (cost to goal or None, {state: cost}).

    `neighbours(state)` yields (next_state, step_cost) pairs. States can
    be anything hashable; put direction into the state when turning
    costs extra. `starts` is a list of start states, as in `bfs`.

    Maze where moving costs 1 and turning 90 degrees costs 1000:
        g = parse_grid(text)
        def step(state):
            pos, d = state
            if g.get(pos + d, "#") != "#":  # off-grid acts as a wall
                yield (pos + d, d), 1
            yield (pos, d.turn_left()), 1000
            yield (pos, d.turn_right()), 1000
        cost, _ = dijkstra([(find_one(g, "S"), E)], step,
                           goal=lambda s: g[s[0]] == "E")

    >>> g = parse_grid("19\\n11", int)   # digits are step costs
    >>> step = lambda p: [(n, g[n]) for n in grid_neighbours(g, p)]
    >>> dijkstra([Vec(0, 0)], step, goal=lambda p: p == Vec(1, 1))[0]  # down, right
    2
    """
    starts = list(starts)
    dist = {s: 0 for s in starts}
    # The counter breaks ties so states never need to be comparable.
    heap = [(0, i, s) for i, s in enumerate(starts)]
    counter = len(heap)
    while heap:
        cost, _, cur = heapq.heappop(heap)
        if cost > dist[cur]:
            continue
        if goal and goal(cur):
            return cost, dist
        for nxt, step_cost in neighbours(cur):
            new = cost + step_cost
            if new < dist.get(nxt, new + 1):
                dist[nxt] = new
                heapq.heappush(heap, (new, counter, nxt))
                counter += 1
    return None, dist

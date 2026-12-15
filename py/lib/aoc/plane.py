# TODO: tests

import math
from collections.abc import Callable, Iterable, Iterator
from functools import cache

from aoc.util import IterableClass

type Point = int
type Vector = int
type XY = tuple[int, int]
type Rect = tuple[XY, XY]
type Point3 = tuple[int, int, int]

_DIR_INDEX = {c: i for i, cs in enumerate(("NU^", "ER>", "SDv", "WL<")) for c in cs}


class Plane:
    def __init__(self, width: int, height: int, origin: XY = (0, 0)) -> None:
        self.width, self.height, self.origin = width, height, origin
        self.span = max(width, height)
        self.stride = s = 2 * self.span + 1
        self.N, self.E, self.S, self.W = -s, 1, s, -1
        self.NE, self.SE, self.SW, self.NW = 1 - s, 1 + s, s - 1, -1 - s
        self.dirs = (self.N, self.E, self.S, self.W)
        self.dirs8 = d8 = (self.N, self.NE, self.E, self.SE, self.S, self.SW, self.W, self.NW)
        # minor optimization for hot loops: lookup vs decoding
        self._right = {d: d8[(i + 2) % 8] for i, d in enumerate(d8)}
        self._left = {d: d8[i - 2] for i, d in enumerate(d8)}

    @classmethod
    def bounding(cls, bounds: Rect) -> Plane:
        (x0, y0), (x1, y1) = bounds
        return cls(x1 - x0 + 1, y1 - y0 + 1, (x0, y0))

    def p(self, x: int, y: int) -> Point:
        ox, oy = self.origin
        return (x - ox) + (y - oy) * self.stride

    def xy(self, p: Point) -> XY:
        y, x = divmod(p, self.stride)
        ox, oy = self.origin
        return x + ox, y + oy

    def dxdy(self, v: Vector) -> XY:
        dy = (v + self.span) // self.stride
        return v - dy * self.stride, dy

    def turn_right(self, v: Vector) -> Vector:
        r = self._right.get(v)
        if r is None:
            dx, dy = self.dxdy(v)
            r = self.offset(-dy, dx)
        return r

    def turn_left(self, v: Vector) -> Vector:
        r = self._left.get(v)
        if r is None:
            dx, dy = self.dxdy(v)
            r = self.offset(dy, -dx)
        return r

    def parse_dir(self, c: str) -> Vector:
        return self.dirs[_DIR_INDEX[c]]

    def neighbors(self, p: Point) -> list[Point]:
        return [p + d for d in self.dirs]

    def offset(self, dx: int, dy: int) -> Vector:
        assert abs(dx) <= self.span, "too big for stride"
        return dx + dy * self.stride

    def mdist(self, a: Point, b: Point) -> int:
        return mdist(self.xy(a), self.xy(b))


class Grid[T = str](Plane, dict[Point, T]):
    def __init__(self, s: str, mapfn: Callable[[str], T] | None = None, *, drop: str = "") -> None:
        lines = s.splitlines()
        Plane.__init__(self, max(len(line) for line in lines), len(lines))
        p, f = self.p, mapfn or (lambda c: c)
        dict.__init__(
            self,
            (
                (p(x, y), f(c))
                for y, line in enumerate(lines)
                for x, c in enumerate(line)
                if c not in drop
            ),
        )

    def __repr__(self) -> str:
        items = "".join(sorted(set(map(str, self.values()))))
        return f'Grid(width={self.width}, height={self.height}, items="{items}")'

    def copy(self) -> Grid[T]:
        # copy.copy is ~10x slower
        g = Grid.__new__(type(self))
        g.__dict__.update(self.__dict__)
        dict.update(g, self)
        return g

    def find(self, value: T) -> Point:
        return next(k for k, v in self.items() if v == value)

    def findall(self, value: T) -> list[Point]:
        return [k for k, v in self.items() if v == value]

    def display(self) -> None:  # pragma: no cover
        for y in range(self.height):
            print("".join(str(self.get(self.p(x, y), " ")) for x in range(self.width)))


## Old tuple-style helpers ############


class Dir(metaclass=IterableClass[XY]):
    N: XY = (0, -1)
    E: XY = (1, 0)
    S: XY = (0, 1)
    W: XY = (-1, 0)

    @classmethod
    def classiter(cls) -> Iterator[XY]:
        return iter([cls.N, cls.E, cls.S, cls.W])

    @classmethod
    @cache
    def neighbors(cls, p: XY) -> Iterable[XY]:
        x, y = p
        return [(x + dx, y + dy) for dx, dy in cls]

    @classmethod
    def parse(cls, s: str) -> XY:
        return (cls.N, cls.E, cls.S, cls.W)[_DIR_INDEX[s]]


class Dir8(metaclass=IterableClass[XY]):
    N: XY = (0, -1)
    NE: XY = (1, -1)
    E: XY = (1, 0)
    SE: XY = (1, 1)
    S: XY = (0, 1)
    SW: XY = (-1, 1)
    W: XY = (-1, 0)
    NW: XY = (-1, -1)

    @classmethod
    def classiter(cls) -> Iterator[XY]:
        return iter([cls.N, cls.NE, cls.E, cls.SE, cls.S, cls.SW, cls.W, cls.NW])

    @classmethod
    @cache
    def neighbors(cls, p: XY) -> Iterable[XY]:
        x, y = p
        return [(x + dx, y + dy) for dx, dy in cls]


def parse_chars(s: str) -> dict[XY, str]:
    lines = s.splitlines()
    return {(x, y): c for y, line in enumerate(lines) for x, c in enumerate(line)}


def parse_points(s: str, char: str) -> set[XY]:
    return {p for p, c in parse_chars(s).items() if c == char}


def mdist(a: XY, b: XY) -> int:
    (ax, ay), (bx, by) = a, b
    return abs(ax - bx) + abs(ay - by)


def opposite(d: XY) -> XY:
    x, y = d
    return (-x, -y)


def addp(p: XY, d: XY) -> XY:
    return p[0] + d[0], p[1] + d[1]


def subp(p: XY, d: XY) -> XY:
    return p[0] - d[0], p[1] - d[1]


def turn_right(d: XY) -> XY:
    x, y = d
    return -y, x


def turn_left(d: XY) -> XY:
    x, y = d
    return y, -x


def area(a: XY, b: XY) -> int:
    return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)


def find_bounds(points: Iterable[XY]) -> Rect:
    xs, ys = zip(*points, strict=True)  # ValueError if empty
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    return (minx, miny), (maxx, maxy)


def line_between(a: XY, b: XY) -> list[XY]:
    if a == b:
        return [a]
    xa, ya = a
    xb, yb = b
    dx = xb - xa
    dy = yb - ya
    gcd = math.gcd(dx, dy)
    step_x = dx // gcd
    step_y = dy // gcd
    return [(xa + i * step_x, ya + i * step_y) for i in range(gcd + 1)]


def print_sparse_grid(points: dict[XY, str]) -> None:  # pragma: no cover
    (min_x, min_y), (max_x, max_y) = find_bounds(points)
    width = max_x - min_x + 1
    height = max_y - min_y + 1
    grid = [["." for _ in range(width)] for _ in range(height)]

    for (x, y), c in points.items():
        grid[y - min_y][x - min_x] = c
    for row in grid:
        print("".join(row))

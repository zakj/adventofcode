# TODO: port solutions to aoc.plane and remove these

from collections.abc import Callable
from typing import overload

from aoc.plane import XY
from aoc.plane import Dir as Dir
from aoc.plane import Dir8 as Dir8
from aoc.plane import Point3 as Point3
from aoc.plane import Rect as Rect
from aoc.plane import addp as addp
from aoc.plane import area as area
from aoc.plane import find_bounds as find_bounds
from aoc.plane import line_between as line_between
from aoc.plane import mdist as mdist
from aoc.plane import opposite as opposite
from aoc.plane import print_sparse_grid as print_sparse_grid
from aoc.plane import subp as subp
from aoc.plane import turn_left as turn_left
from aoc.plane import turn_right as turn_right

__all__ = ["Grid"]

type Point = XY
type Vector = XY


class Grid[T = str]:
    height: int
    width: int

    def __init__(self, s: str, mapfn: Callable[[str], T] | None = None) -> None:
        lines = s.splitlines()
        f = mapfn or (lambda c: c)
        self.data = {(x, y): f(c) for y, line in enumerate(lines) for x, c in enumerate(line)}
        self.height = len(lines)
        self.width = len(lines[0])

    def __repr__(self) -> str:
        items = "".join(sorted(set(map(str, self.data.values()))))
        return f'Grid(width={self.width}, height={self.height}, items="{items}")'

    def __contains__(self, item: Point) -> bool:
        return item in self.data

    def __getitem__(self, item: Point) -> T:
        return self.data[item]

    def __setitem__(self, item: Point, value: T) -> None:
        self.data[item] = value

    def find(self, value: T) -> Point:
        return next(k for k, v in self.data.items() if v == value)

    def findall(self, value: T) -> list[Point]:
        return [k for k, v in self.data.items() if v == value]

    @overload
    def get(self, item: Point) -> T | None: ...
    @overload
    def get(self, item: Point, default: T) -> T: ...
    def get(self, item: Point, default: T | None = None) -> T | None:
        return self.data.get(item, default)

    def display(self) -> None:  # pragma: no cover
        for y in range(self.height):
            print("".join(str(self[x, y]) for x in range(self.width)))

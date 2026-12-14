# TODO: port solutions to aoc.plane and remove these

from collections.abc import Callable
from typing import overload

from aoc.plane import (
    XY,
    Dir,
    Dir8,
    Point3,
    Rect,
    addp,
    area,
    find_bounds,
    line_between,
    mdist,
    opposite,
    print_sparse_grid,
    subp,
    turn_left,
    turn_right,
)

__all__ = [
    "Dir",
    "Dir8",
    "Grid",
    "Point",
    "Point3",
    "Rect",
    "Vector",
    "addp",
    "area",
    "find_bounds",
    "line_between",
    "mdist",
    "opposite",
    "print_sparse_grid",
    "subp",
    "turn_left",
    "turn_right",
]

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

from collections import defaultdict
from itertools import product
from math import isqrt

from aoc import main
from aoc.coords import Point, subp
from aoc.parse import all_numbers

Lights = dict[int, set[int]]


def parse(s: str) -> Lights:
    lights = defaultdict(set)
    for line in s.splitlines():
        src, *dsts = all_numbers(line, unsigned=True)
        for dst in dsts:
            lights[src].add(dst)
            lights[dst].add(src)
    return lights


def build_grid(lights: Lights) -> dict[int, Point]:
    corner = next(n for n in lights if len(lights[n]) == 2)
    grid = {corner: (0, 0)}
    size = isqrt(len(lights))

    row = [corner]
    for x in range(1, size):
        light = next(n for n in lights[row[-1]] if len(lights[n]) < 4 and n not in grid)
        grid[light] = (x, 0)
        row.append(light)

    for y in range(1, size):
        next_row = []
        for x, light in enumerate(row):
            next_light = next(n for n in lights[light] if n not in grid)
            grid[next_light] = (x, y)
            next_row.append(next_light)
        row = next_row

    return grid


def center_light(lights: Lights) -> int:
    grid = build_grid(lights)
    size = isqrt(len(lights))
    mid = (size // 2, size // 2)
    return next(n for n, p in grid.items() if p == mid)


def orient(p: Point, sx: int, sy: int, swap: bool) -> Point:
    x, y = p
    if swap:
        x, y = y, x
    return sx * x, sy * y


def anchored_position(lights: Lights) -> str:
    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    grid = build_grid(lights)
    for o in product((1, -1), (1, -1), (False, True)):
        offset = subp(orient(grid[1], *o), anchors[1])
        if all(
            subp(orient(grid[light], *o), anchor) == offset for light, anchor in anchors.items()
        ):
            x, y = subp(orient(grid[2026], *o), offset)
            return f"{x},{y}"

    raise ValueError("no match")


if __name__ == "__main__":
    main(
        lambda s: center_light(parse(s)),
        lambda s: anchored_position(parse(s)),
    )

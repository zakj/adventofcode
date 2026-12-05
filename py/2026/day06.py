from collections import deque
from math import sqrt

from aoc import main
from aoc.coords import Point, subp
from aoc.parse import line_parser


@line_parser
def parse(line: str) -> tuple[int, set[int]]:
    id, conns = line.split("-")
    return int(id), {int(d) for d in conns.split(",")}


def part1_broken(lights_list) -> int:
    lights = {}
    for src, dsts in lights_list:
        if src not in lights:
            lights[src] = dsts
        else:
            lights[src] |= dsts
        for dst in dsts:
            if dst not in lights:
                lights[dst] = {src}
            else:
                lights[dst].add(src)

    for k, v in lights.items():
        if len(v) == 2:
            start = k
            break
    else:
        raise Exception()

    size = int(sqrt(len(lights)))
    grid = {(0, 0): start}
    grid_rev = {start: (0, 0)}
    q = deque([((0, 0), l) for l in lights[start]])
    while q:
        (px, py), cur = q.popleft()
        if cur in grid_rev:
            continue
        next_grid = (px + 1, py)
        if next_grid in grid or (next_grid[0] >= size):
            next_grid = (px, py + 1)
        if next_grid in grid:
            raise Exception
        grid[next_grid] = cur
        grid_rev[cur] = next_grid
        q += [(next_grid, l) for l in list(lights[cur])]

    return grid[size // 2, size // 2]


def part1(lights_list) -> int:
    lights = {}
    for src, dsts in lights_list:
        if src not in lights:
            lights[src] = dsts
        else:
            lights[src] |= dsts
        for dst in dsts:
            if dst not in lights:
                lights[dst] = {src}
            else:
                lights[dst].add(src)

    for k, v in lights.items():
        if len(v) == 2:
            start = k
            break
    else:
        raise Exception()

    size = int(sqrt(len(lights)))
    top: list[int] = [start]
    cur = start
    while len(top) < size:
        for n in lights[cur]:
            if len(lights[n]) < 4 and n not in top:
                top.append(n)
                cur = n
                break

    seen = set(top)
    rows = [top]
    while len(rows) < size:
        row: list[int] = []
        for light in rows[-1]:
            (n,) = lights[light] - seen
            row.append(n)
        seen |= set(row)
        rows.append(row)

    return rows[size // 2][size // 2]


def part2(lights_list) -> Point:
    lights = {}
    for src, dsts in lights_list:
        if src not in lights:
            lights[src] = dsts
        else:
            lights[src] |= dsts
        for dst in dsts:
            if dst not in lights:
                lights[dst] = {src}
            else:
                lights[dst].add(src)

    for k, v in lights.items():
        if len(v) == 2:
            start = k
            break
    else:
        raise Exception()

    size = int(sqrt(len(lights)))
    top: list[int] = [start]
    cur = start
    while len(top) < size:
        for n in lights[cur]:
            if len(lights[n]) < 4 and n not in top:
                top.append(n)
                cur = n
                break

    seen = set(top)
    rows = [top]
    while len(rows) < size:
        row: list[int] = []
        for light in rows[-1]:
            (n,) = lights[light] - seen
            row.append(n)
        seen |= set(row)
        rows.append(row)

    def coords(rows, needle: int) -> Point:
        for y, row in enumerate(rows):
            for x, light in enumerate(row):
                if light == needle:
                    return (x, y)
        raise Exception

    def check(rows):
        a = subp(coords(rows, 1), (47, 30))
        b = subp(coords(rows, 2), (29, 59))
        c = subp(coords(rows, 3), (56, 35))
        if a == b == c:
            return a
        return None

    # print("\n".join([" ".join(str(c) for c in row) for row in rows]) + "\n")
    for _ in range(4):
        rows = [x for x in zip(*reversed(rows))]
        # print("\n".join([" ".join(str(c) for c in row) for row in rows]) + "\n")
        if offs := check(rows):
            return subp(coords(rows, 2026), offs)

    rows = [x for x in zip(*rows)]
    for _ in range(4):
        rows = [x for x in zip(*reversed(rows))]
        # print("\n".join([" ".join(str(c) for c in row) for row in rows]) + "\n")
        if offs := check(rows):
            return subp(coords(rows, 2026), offs)

    raise Exception


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: ",".join(str(x) for x in part2(parse(s))),
    )

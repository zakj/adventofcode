from itertools import permutations

from aoc import main
from aoc.coords import Grid


def parse(s: str) -> Grid:
    return Grid(s)


def part1(g: Grid) -> int:
    squares = 0
    max_d = max(g.width, g.height)
    for x in range(0, g.width):
        for y in range(0, g.height):
            if g[x, y] != "#":
                continue
            for d in range(1, min(max_d - x, max_d - y)):
                if g[x + d, y] == "#" and g[x, y + d] == "#" and g[x + d, y + d] == "#":
                    squares += 1
    return squares


def part2(g: Grid) -> int:
    squares = 0
    trees = set(g.findall("#"))
    for (ax, ay), (bx, by) in permutations(trees, 2):
        dx = bx - ax
        dy = by - ay
        candidates = [(ax - dy, ay + dx), (bx - dy, by + dx)]
        if all(p in trees for p in candidates):
            squares += 1
    return int(squares / 4)


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(parse(s)),
    )

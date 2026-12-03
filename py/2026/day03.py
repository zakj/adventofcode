from itertools import combinations

from aoc import main
from aoc.coords import Grid, Point, find_bounds

Trees = set[Point]


def parse(s: str) -> Trees:
    return set(Grid(s).findall("#"))


def count_aligned_squares(trees: Trees) -> int:
    _, (max_x, max_y) = find_bounds(trees)
    squares = 0
    for x, y in trees:
        for d in range(1, min(max_x - x, max_y - y) + 1):
            if (x + d, y) in trees and (x, y + d) in trees and (x + d, y + d) in trees:
                squares += 1
    return squares


def count_all_squares(trees: Trees) -> int:
    squares = 0
    for (ax, ay), (bx, by) in combinations(sorted(trees), 2):
        dx, dy = bx - ax, by - ay
        if dx <= 0 or dy < 0:
            continue
        if (ax - dy, ay + dx) in trees and (bx - dy, by + dx) in trees:
            squares += 1
    return squares


if __name__ == "__main__":
    main(
        lambda s: count_aligned_squares(parse(s)),
        lambda s: count_all_squares(parse(s)),
    )

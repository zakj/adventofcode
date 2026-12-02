from collections import Counter
from itertools import pairwise

from aoc import main

positions = {c: n for n, c in enumerate("roygbv")}
start = "r"


def distance(src: str, dst: str) -> int:
    return (positions[dst] - positions[src]) % len(positions) or len(positions)


def total_distance(program: str) -> int:
    return sum(distance(cur, dst) for cur, dst in pairwise(start + program.strip()))


def rearranged_total_distance(program: str) -> int:
    remaining = Counter(program.strip())
    traveled = 0
    cur = start
    while remaining:
        dst = max(remaining, key=lambda c: distance(cur, c))
        traveled += distance(cur, dst) + len(positions) * (remaining.pop(dst) - 1)
        cur = dst
    return traveled


if __name__ == "__main__":
    main(
        total_distance,
        rearranged_total_distance,
    )

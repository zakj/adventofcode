from collections import Counter

from aoc import main

positions = {c: n for n, c in enumerate("roygbv")}


def distance(src: str, dst: str) -> int:
    if positions[src] < positions[dst]:
        return positions[dst] - positions[src]
    elif positions[src] > positions[dst]:
        return len(positions) - positions[src] + positions[dst]
    else:
        return len(positions)


def total_distance(program: str) -> int:
    traveled = 0
    cur = "r"
    for c in program.strip():
        traveled += distance(cur, c)
        cur = c
    return traveled


def rearranged_total_distance(program: str) -> int:
    remaining = dict(Counter(program.strip()))
    traveled = 0
    cur = "r"
    while remaining:
        dist, c = max([(distance(cur, c), c) for c in remaining])
        traveled += dist
        cur = c
        remaining[c] -= 1
        if remaining[c] < 1:
            del remaining[c]
    return traveled


if __name__ == "__main__":
    main(
        lambda s: total_distance(s),
        lambda s: rearranged_total_distance(s),
    )

from collections import Counter
from itertools import cycle

from aoc import main

waypoints = "roygbv"
w = {c: n for n, c in enumerate(waypoints)}


def part1(program: str) -> int:
    traveled = 0
    cur = "r"
    for c in program.strip():
        if w[c] == w[cur]:
            traveled += len(w)
        elif w[c] > w[cur]:
            traveled += w[c] - w[cur]
        elif w[c] < w[cur]:
            traveled += len(w) - w[cur] + w[c]
        cur = c
    return traveled


def part2(program: str) -> int:
    p = Counter(program.strip())
    traveled = 0
    cur = "r"
    while p.total():
        print(p)
        best = []
        for c, n in w.items():
            if p[c] < 1:
                continue
            value = 0
            if w[c] == w[cur]:
                value = len(w)
            elif w[c] > w[cur]:
                value = w[c] - w[cur]
            elif w[c] < w[cur]:
                value = len(w) - w[cur] + w[c]
            best.append((value, c))
        best.sort(reverse=True)
        print("B", best)
        value, c = best[0]
        traveled += value
        cur = c
        p.subtract({c: 1})
        print("  ", p)

    return traveled


if __name__ == "__main__":
    main(
        lambda s: part1(s),
        lambda s: part2(s),
    )

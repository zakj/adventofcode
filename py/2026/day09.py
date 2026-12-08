from aoc import main
from aoc.coords import Dir, Dir8, Grid, Point, Vector, opposite, print_sparse_grid, subp, addp


def parse(s: str) -> Grid:
    return Grid(s)


x = frozenset({((0, 0), (1, 1))})


xx: dict[frozenset[Point], str] = {
    frozenset({Dir.E, Dir.S}): "F",
    frozenset({Dir.W, Dir.S}): "7",
    frozenset({Dir.W, Dir.N}): "J",
    frozenset({Dir.E, Dir.N}): "L",
    frozenset({Dir.S, Dir.N}): "|",
    frozenset({Dir.E, Dir.W}): "-",
}

# rev_xx = {c: frozenset({opposite(d) for d in dirs}) for dirs, c in xx.items()}
rev_xx = {c: frozenset({opposite(d) for d in dirs}) for dirs, c in xx.items()}
rev_xx["."] = frozenset(Dir)

costs = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def part1(grid: Grid):
    changed = True
    passable = set(xx.values()) | {"."}
    while changed:
        changed = False
        for p in grid.findall("."):
            neighbors = [n for n in Dir.neighbors(p) if grid.get(n, "#") in passable]

            walkable: list[Vector] = []
            for n in neighbors:
                dir = subp(n, p)
                if dir in rev_xx[grid[n]]:
                    walkable.append(dir)
            if len(walkable) == 2:
                nn = xx[frozenset(walkable)]
                grid[p] = nn
                changed = True
            else:
                walkable = [d for d in walkable if grid[addp(p, d)] != "."]
                if len(walkable) == 2:
                    nn = xx[frozenset(walkable)]
                    grid[p] = nn
                    changed = True

    cost = 0
    for char, base in costs.items():
        for x, y in grid.findall(char):
            cost += (1 + y + (x * 1000)) * base

    # print_sparse_grid(grid.data)
    return cost


def part2(grid: Grid):
    changed = True
    passable = set(xx.values()) | {"."}
    while changed:
        changed = False
        for p in grid.findall("."):
            neighbors = [n for n in Dir.neighbors(p) if grid.get(n, "#") in passable]

            walkable: list[Vector] = []
            for n in neighbors:
                dir = subp(n, p)
                if dir in rev_xx[grid[n]]:
                    walkable.append(dir)
            if len(walkable) == 2:
                nn = xx[frozenset(walkable)]
                grid[p] = nn
                changed = True
            else:
                walkable = [d for d in walkable if grid[addp(p, d)] != "."]
                if len(walkable) == 2:
                    nn = xx[frozenset(walkable)]
                    grid[p] = nn
                    changed = True

    # TODO draw the rest of the fucking owl

    cost = 0
    for char, base in costs.items():
        for x, y in grid.findall(char):
            cost += (1 + y + (x * 1000)) * base

    # print_sparse_grid(grid.data)
    return cost


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(parse(s)),
        # isolate=0,
    )

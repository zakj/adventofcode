from dataclasses import dataclass
from itertools import combinations

from aoc import main
from aoc.coords import Dir, Grid, Point, Vector, addp, opposite, print_sparse_grid, subp

xx: dict[frozenset[Point], str] = {
    frozenset({Dir.E, Dir.S}): "F",
    frozenset({Dir.W, Dir.S}): "7",
    frozenset({Dir.W, Dir.N}): "J",
    frozenset({Dir.E, Dir.N}): "L",
    frozenset({Dir.S, Dir.N}): "|",
    frozenset({Dir.E, Dir.W}): "-",
}

TRACE_EDGES: dict[str, set[Vector]] = {
    ".": set(Dir),
    "#": set(),
    "|": {Dir.N, Dir.S},
    "-": {Dir.E, Dir.W},
    "F": {Dir.E, Dir.S},
    "7": {Dir.S, Dir.W},
    "L": {Dir.N, Dir.E},
    "J": {Dir.N, Dir.W},
}

TRACE_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

Edges = dict[Point, set[Point]]


def parse_round2(s: str) -> Edges:
    return {
        (x, y): {addp((x, y), d) for d in TRACE_EDGES[c]}
        for y, line in enumerate(s.splitlines())
        for x, c in enumerate(line)
    }


def time_to_print(edges: dict[Point, set[Point]]) -> int:
    costs = {frozenset(TRACE_EDGES[c]): cost for c, cost in TRACE_COSTS.items()}
    return sum(
        costs.get(frozenset({subp(n, (x, y)) for n in ns}), 0) * (1 + y + x * 1000)
        for (x, y), ns in edges.items()
    )


def partial_repair(s: str) -> Edges:
    edges = parse_round2(s)
    changed = True
    while changed:
        changed = False
        for p, neighbors in edges.items():
            if len(neighbors) == 2:
                continue
            neighbors = {n for n in neighbors if n in edges and p in edges[n]}
            if edges[p] != neighbors:
                edges[p] = neighbors
                changed = True
            forced = {n for n in neighbors if len(edges[n]) == 2}
            if len(forced) == 2:
                edges[p] = forced
                changed = True
    return edges


def connected_circuit(s: str) -> Edges:
    edges = partial_repair(s)
    changed = True
    while changed:
        changed = False
        for p, neighbors in edges.items():
            if len(neighbors) == 2:
                continue
            forced = {n for n in neighbors if len(edges[n]) == 2}
            if len(forced) == 1:
                edges[p] = forced
                changed = True
    return edges
    return edges


# XXX remove me
def print_thing(edges: dict[Point, set[Point]]):
    invert_edges = {frozenset(v): k for k, v in TRACE_EDGES.items()}
    char_grid = {
        p: invert_edges.get(frozenset(subp(n, p) for n in ns), ".") for p, ns in edges.items()
    }
    print_sparse_grid(char_grid)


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


@dataclass
class Trace:
    c: str
    ms: int
    to: set[Vector]


traces: list[Trace] = [
    Trace(".", 0, {Dir.N, Dir.E, Dir.S, Dir.W}),
    Trace("|", 2, {Dir.N, Dir.S}),
    Trace("-", 3, {Dir.E, Dir.W}),
    Trace("F", 5, {Dir.E, Dir.S}),
    Trace("7", 7, {Dir.S, Dir.W}),
    Trace("L", 11, {Dir.N, Dir.E}),
    Trace("J", 13, {Dir.N, Dir.W}),
]


def parse(s: str) -> Grid:
    return Grid(s)
    d = {trace.c: trace.to for trace in traces}
    return Grid(s, mapfn=lambda c: d.get(c, set()))


# questions:
# - can I walk from here to a trace
# - of this set of neighbors, is exactly two walkable?
# - of this set of neighbors, am I forced by two to walk there?
# what if we stored a grid of sets of possible destinations? pull Dir out of it entirely. call it edges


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

    allowed: dict[Point, set[str]]
    tests = (1, 5), (2, 5)
    # for p in grid.findall('.'):
    for p in tests:
        neighbors = [n for n in Dir.neighbors(p) if grid.get(n, "#") in passable]
        walkable = []
        for n in neighbors:
            dir = subp(n, p)
            if dir in rev_xx[grid[n]]:
                walkable.append(dir)
        combos = list(combinations(walkable, 2))
        # need to handle forced direction
        print(p, walkable)
        for c in combos:
            ds = frozenset({opposite(d) for d in c})
            print("-->", ds, xx[frozenset(c)])

    cost = 0
    for char, base in costs.items():
        for x, y in grid.findall(char):
            cost += (1 + y + (x * 1000)) * base

    print_sparse_grid(grid.data)
    return cost


if __name__ == "__main__":
    main(
        lambda s: time_to_print(partial_repair(s)),
        lambda s: time_to_print(connected_circuit(s)),
        # lambda s: part1(parse(s)),
        # lambda s: part2(parse(s)),
    )

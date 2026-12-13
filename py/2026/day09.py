from aoc import main
from aoc.coords import Dir, Grid, Point, Vector, addp, subp

TRACES: dict[str, tuple[set[Vector], int]] = {
    ".": (set(Dir), 0),
    "|": ({Dir.N, Dir.S}, 2),
    "-": ({Dir.E, Dir.W}, 3),
    "F": ({Dir.E, Dir.S}, 5),
    "7": ({Dir.S, Dir.W}, 7),
    "L": ({Dir.N, Dir.E}, 11),
    "J": ({Dir.N, Dir.W}, 13),
}

TRACE_EDGES = {c: dirs for c, (dirs, _) in TRACES.items()}
TRACE_COSTS = {frozenset(dirs): cost for _, (dirs, cost) in TRACES.items() if cost}

Edges = dict[Point, set[Point]]


def parse(s: str) -> Edges:
    grid = Grid(s)
    return {p: {addp(p, d) for d in TRACE_EDGES[c]} for p, c in grid.data.items() if c != "#"}


def time_to_print(edges: Edges) -> int:
    return sum(
        TRACE_COSTS.get(frozenset({subp(n, (x, y)) for n in ns}), 0) * (1 + y + x * 1000)
        for (x, y), ns in edges.items()
    )


def partial_repair(edges: Edges) -> Edges:
    q = set(edges)
    while q:
        p = q.pop()

        valid = {n for n in edges[p] if n in edges and p in edges[n]}
        if len(valid) > 2:
            forced = {n for n in valid if len(edges[n]) == 2}
            if len(forced) == 2:
                valid = forced

        if valid != edges[p]:
            affected = {n for n in edges[p] | valid if n in edges}
            edges[p] = valid
            q |= affected

    return edges


def other_endpoint(edges: Edges, prev: Point, cur: Point) -> Point:
    while len(edges[cur]) == 2:
        (step,) = edges[cur] - {prev}
        prev, cur = cur, step
    return cur


def prune_premature_loops(edges: Edges) -> bool:
    pruned = False
    for p, ns in edges.items():
        if len(ns) == 2:
            continue
        locked = {n for n in ns if len(edges[n]) == 2}
        if len(locked) == 1:
            (start,) = locked
            end = other_endpoint(edges, p, start)
            if end in ns:
                edges[p] = ns - {end}
                pruned = True
    return pruned


def connected_circuit(edges: Edges) -> Edges:
    while True:
        partial_repair(edges)
        if not prune_premature_loops(edges):
            return edges


if __name__ == "__main__":
    main(
        lambda s: time_to_print(partial_repair(parse(s))),
        lambda s: time_to_print(connected_circuit(parse(s))),
    )

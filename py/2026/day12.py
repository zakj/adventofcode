from collections import defaultdict
from collections.abc import Hashable
from dataclasses import dataclass
from itertools import combinations

from aoc import main
from aoc.graph import Edges, WeightFn, shortest_path_length
from aoc.plane import XY, Dir, Grid, Point, opposite
from aoc.util import chunks

Costs = dict[frozenset[XY], int]


@dataclass
class Room:
    recursive: Grid
    mundane: Grid


def parse(s: str) -> dict[str, Room]:
    rooms = {}
    for header, recursive, mundane in chunks(s.split("\n\n"), 3):
        name = header.split('"')[1]
        rooms[name] = Room(Grid(recursive), Grid(mundane))
    return rooms


def center(grid: Grid) -> dict[XY, Point]:
    mid_x, mid_y = grid.width // 2, grid.height // 2
    return {
        Dir.N: grid.p(mid_x, 0),
        Dir.E: grid.p(grid.width - 1, mid_y),
        Dir.S: grid.p(mid_x, grid.height - 1),
        Dir.W: grid.p(0, mid_y),
    }


def measure_exits[T: Hashable](
    edges: Edges[T], exits: dict[XY, T], weight: WeightFn[T] | None = None
) -> Costs:
    costs = {}
    for start, end in combinations(Dir, 2):
        dist = shortest_path_length(edges, exits[start], exits[end], weight=weight)
        if dist != -1:
            costs[frozenset({start, end})] = dist
    return costs


def mundane_costs(grid: Grid) -> Costs:
    walkable = set(grid.findall("."))
    edges = {p: {n for n in grid.neighbors(p) if n in walkable} for p in walkable}
    return measure_exits(edges, center(grid))


def scale_up_costs(grid: Grid, sub_costs: dict[str, Costs]) -> Costs:
    edges = defaultdict(set)
    weights = {}

    def connect(u, v, cost: int) -> None:
        edges[u].add(v)
        edges[v].add(u)
        weights[u, v] = weights[v, u] = cost

    for p, name in grid.items():
        costs = sub_costs[name]

        for a, b in combinations(Dir, 2):
            cost = costs.get(frozenset({a, b}))
            if cost is not None:
                connect((p, a), (p, b), cost)

        for side in Dir:
            npos = p + grid.offset(*side)
            if npos in grid:
                connect((p, side), (npos, opposite(side)), 1)

    exits = {side: (pos, side) for side, pos in center(grid).items()}
    return measure_exits(edges, exits, weight=lambda u, v: weights[u, v])


def cross_recursive_workshop(rooms: dict[str, Room], recursive_count=8) -> int:
    costs = {name: mundane_costs(room.mundane) for name, room in rooms.items()}
    for _ in range(recursive_count + 1):
        costs = {name: scale_up_costs(room.recursive, costs) for name, room in rooms.items()}
    return costs["T"][frozenset({Dir.W, Dir.E})]


if __name__ == "__main__":
    main(
        lambda s: cross_recursive_workshop(parse(s)),
    )

from functools import cache
from math import prod

from aoc import main
from aoc.coords import Dir, Grid, Point, addp
from aoc.graph import Goal, shortest_path_length
from aoc.parse import paras

Edges = dict[Point, set[Point]]
State = tuple[Point, ...]


def parse(s: str):
    return [Grid("\n".join(para)) for para in paras(s)]


def build_edges(grid: Grid) -> Edges:
    walkable = set(grid.findall(".") + grid.findall("@") + grid.findall("S"))
    return {p: {n for n in Dir.neighbors(p) if n in walkable} for p in walkable}


def independent_robots(grid: Grid) -> int:
    edges = build_edges(grid)
    goal = Goal[Point](lambda p: grid[p] == "S")
    return sum(shortest_path_length(edges, robot, goal) for robot in grid.findall("@"))


class SyncedMaze:
    def __init__(self, edges: Edges):
        self.moves = [{p: addp(p, d) if addp(p, d) in edges[p] else p for p in edges} for d in Dir]

    def __getitem__(self, state: State) -> set[State]:
        return {tuple(m[p] for p in state) for m in self.moves}


def synced_robots(grid: Grid) -> int:
    edges = build_edges(grid)
    robots = tuple(grid.findall("@"))

    dist = {}
    for s in grid.findall("S"):
        dist.update(shortest_path_length(edges, s))

    @cache
    def heuristic(state: State) -> int:
        return max(dist[p] for p in state)

    goal = Goal(lambda state: heuristic(state) == 0)
    cost = shortest_path_length(
        SyncedMaze(edges), robots, goal, weight=lambda u, v: 1 + heuristic(v) - heuristic(u)
    )
    return cost + heuristic(robots)


if __name__ == "__main__":
    main(
        lambda s: prod(independent_robots(g) for g in parse(s)),
        lambda s: prod(synced_robots(g) for g in parse(s)),
        # profile=1,
    )

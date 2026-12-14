from functools import cache
from math import prod

from aoc import main
from aoc.graph import Goal, shortest_path_length
from aoc.parse import paras
from aoc.plane import Grid, Point

Edges = dict[Point, set[Point]]
State = tuple[Point, ...]


def parse(s: str):
    return [Grid("\n".join(para)) for para in paras(s)]


def find_walkable(grid: Grid) -> set[Point]:
    return {p for p, c in grid.items() if c in ".@S"}


def build_edges(grid: Grid) -> Edges:
    walkable = find_walkable(grid)
    return {p: {n for n in grid.neighbors(p) if n in walkable} for p in walkable}


def independent_robots(grid: Grid) -> int:
    edges = build_edges(grid)
    goal = Goal[Point](lambda p: grid[p] == "S")
    return sum(shortest_path_length(edges, robot, goal) for robot in grid.findall("@"))


class SyncedMaze:
    def __init__(self, grid: Grid):
        walkable = find_walkable(grid)
        self.moves = [{p: p + d if p + d in walkable else p for p in walkable} for d in grid.dirs]

    def __getitem__(self, state: State) -> set[State]:
        return {tuple(map(m.__getitem__, state)) for m in self.moves}


def synced_robots(grid: Grid) -> int:
    edges = build_edges(grid)
    robots = tuple(grid.findall("@"))

    dist = {}
    for s in grid.findall("S"):
        dist.update(shortest_path_length(edges, s))

    @cache
    def heuristic(state: State) -> int:
        return max(map(dist.__getitem__, state))

    goal = Goal(lambda state: heuristic(state) == 0)
    cost = shortest_path_length(
        SyncedMaze(grid),
        robots,
        goal,
        weight=lambda u, v: 1 + heuristic(v) - heuristic(u),
    )
    return cost + heuristic(robots)


if __name__ == "__main__":
    main(
        lambda s: prod(independent_robots(g) for g in parse(s)),
        lambda s: prod(synced_robots(g) for g in parse(s)),
    )

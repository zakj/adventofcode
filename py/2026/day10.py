from math import prod

from aoc import main
from aoc.coords import Dir, Grid, Point
from aoc.graph import Goal, shortest_path_length
from aoc.parse import paras


def parse(s: str):
    return [Grid("\n".join(para)) for para in paras(s)]


def solve_grid(grid: Grid):
    robots = grid.findall("@")
    shelters = grid.findall("S")
    edges = {}
    for p in grid.findall(".") + robots + shelters:
        edges[p] = {n for n in Dir.neighbors(p) if grid.get(n, "#") != "#"}

    goal = Goal[Point](lambda p: p in shelters)
    total = 0
    for robot in robots:
        total += shortest_path_length(edges, robot, goal)
        print(total)
    return total


def part1(grids: list[Grid]) -> int:
    return prod(solve_grid(grid) for grid in grids)


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        # lambda s: part2(parse(s)),
    )

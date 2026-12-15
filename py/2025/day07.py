from functools import cache

from aoc import main
from aoc.plane import Grid, Point


def parse(input: str) -> tuple[Grid, Point]:
    grid = Grid(input)
    return grid, grid.find("S")


def count_splits(grid: Grid, start: Point) -> int:
    visited = {start}
    queue = [start]
    splits = 0
    while queue:
        beam = queue.pop()
        beam += grid.S
        if beam in visited:
            continue
        visited.add(beam)
        if beam not in grid:
            pass
        elif grid[beam] == "^":
            splits += 1
            queue.append(beam + grid.W)
            queue.append(beam + grid.E)
        else:
            queue.append(beam)
    return splits


def count_timelines(grid: Grid, start: Point) -> int:
    @cache
    def count(p: Point) -> int:
        if p not in grid:
            return 1
        if grid[p] == "^":
            return count(p + grid.W) + count(p + grid.E)
        return count(p + grid.S)

    return count(start)


if __name__ == "__main__":
    main(
        lambda s: count_splits(*parse(s)),
        lambda s: count_timelines(*parse(s)),
    )

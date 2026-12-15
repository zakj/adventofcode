from aoc import main
from aoc.plane import Grid, Point


def parse(s: str) -> Grid:
    grid = Grid(s)
    for p in grid.findall("."):
        del grid[p]
    return grid


def neighbor_rolls(grid: Grid, p: Point) -> set[Point]:
    return {p + d for d in grid.dirs8 if p + d in grid}


def is_accessible(grid: Grid, p: Point) -> bool:
    return len(neighbor_rolls(grid, p)) < 4


def accessible_rolls(grid: Grid) -> set[Point]:
    return {p for p in grid if is_accessible(grid, p)}


def removable_rolls(grid: Grid) -> set[Point]:
    todo = set(grid)
    removed = set()
    while todo:
        p = todo.pop()
        if is_accessible(grid, p):
            removed.add(p)
            del grid[p]
            todo |= neighbor_rolls(grid, p)
    return removed


if __name__ == "__main__":
    main(
        lambda s: len(accessible_rolls(parse(s))),
        lambda s: len(removable_rolls(parse(s))),
    )

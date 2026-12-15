from aoc import main
from aoc.graph import IterableEdges, shortest_path_length
from aoc.plane import Grid, Point


def parse(s: str) -> tuple[Grid, IterableEdges[Point]]:
    grid = Grid(s)
    edges = {p: {n for n in grid.neighbors(p) if c == grid.get(n)} for p, c in grid.items()}
    return grid, edges


def find_regions(G: IterableEdges[Point]) -> list[set[Point]]:
    seen = set()
    regions = []
    for point in G:
        if point in seen:
            continue
        region = set(shortest_path_length(G, point))
        seen |= region
        regions.append(region)
    return regions


def price_by_perimeter(s: str) -> int:
    _, edges = parse(s)
    regions = find_regions(edges)

    total = 0
    for region in regions:
        area = len(region)
        perimeter = sum(4 - len(edges[p]) for p in region)
        total += area * perimeter
    return total


def price_by_sides(s: str) -> int:
    grid, edges = parse(s)
    regions = find_regions(edges)

    total = 0
    for region in regions:
        area = len(region)
        sides = count_corners(grid, region)
        total += area * sides
    return total


def count_corners(grid: Grid, region: set[Point]) -> int:
    corners = 0
    for p in region:
        for d in grid.dirs:
            r = grid.turn_right(d)
            a, b, diag = p + d, p + r, p + r + d
            if (a not in region and b not in region) or (
                a in region and b in region and diag not in region
            ):
                corners += 1
    return corners


if __name__ == "__main__":
    main(price_by_perimeter, price_by_sides)

from aoc import main
from aoc.plane import Grid, Point, Vector


class StringGrid(Grid[str]):
    def substr(self, start: Point, dir: Vector, length: int) -> str:
        rv: list[str] = []
        cur = start
        while len(rv) < length:
            rv.append(self.get(cur, ""))
            cur += dir
        return "".join(rv)


def count_xmas(s: str) -> int:
    grid = StringGrid(s)
    count = 0
    for p in grid.findall("X"):
        count += len([1 for dir in grid.dirs8 if grid.substr(p, dir, 4) == "XMAS"])
    return count


def count_cross_mas(s: str) -> int:
    grid = StringGrid(s)
    goal = set("MAS")
    count = 0
    for p in grid.findall("A"):
        if (
            set(grid.substr(p - grid.SE, grid.SE, 3))
            == set(grid.substr(p - grid.NE, grid.NE, 3))
            == goal
        ):
            count += 1
    return count


if __name__ == "__main__":
    main(count_xmas, count_cross_mas)

from functools import cache
from itertools import pairwise

from aoc import main
from aoc.graph import all_shortest_paths
from aoc.plane import Grid, Point

NUMERIC = """
789
456
123
 0A
"""

DIRECTIONAL = """
 ^A
<v>
"""


class Keypad:
    def __init__(self, layout: str):
        self.grid = grid = Grid(layout, drop=" ")
        self.cur = grid.find("A")
        self.dir_keys = {grid.N: "^", grid.E: ">", grid.S: "v", grid.W: "<"}

    def __getitem__(self, p: Point) -> set[Point]:
        return {n for n in self.grid.neighbors(p) if n in self.grid}

    def path_to_key(self, path: list[Point]) -> str:
        return "".join([self.dir_keys[b - a] for a, b in pairwise(path)]) + "A"


@cache
def rr(nbots: int, keys: str, is_first=False) -> int:
    bot = Keypad(NUMERIC if is_first else DIRECTIONAL)
    total = 0
    for c in keys:
        end = bot.grid.find(c)
        paths = [bot.path_to_key(p) for p in all_shortest_paths(bot, bot.cur, end)]
        if nbots == 0:
            total += len(paths[0])
        else:
            total += min(rr(nbots - 1, nkeys) for nkeys in paths)
        bot.cur = end
    return total


def keypad_complexity(s: str, bot_count: int) -> int:
    codes = s.splitlines()
    return sum(int(code[:-1]) * rr(bot_count, code, True) for code in codes)


if __name__ == "__main__":
    main(
        lambda s: keypad_complexity(s, 2),
        lambda s: keypad_complexity(s, 25),
    )

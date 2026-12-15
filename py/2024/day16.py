from aoc import main
from aoc.graph import Goal, all_shortest_paths, shortest_path_length
from aoc.plane import Grid, Point, Vector

type Node = tuple[Point, Vector]


class Maze:
    def __init__(self, s: str):
        self.grid = grid = Grid(s, drop="#")
        self.start = grid.find("S"), grid.E
        self.end = grid.find("E")
        self.turns = {d: (d, grid.turn_right(d), grid.turn_left(d)) for d in grid.dirs}

    def __getitem__(self, node: Node) -> set[Node]:
        p, dir = node
        return {(p + nd, nd) for nd in self.turns[dir] if p + nd in self.grid}

    def weight(self, a: Node, b: Node) -> int:
        return 1 if a[1] == b[1] else 1001


def lowest_reindeer_score(s: str) -> int:
    G = Maze(s)
    goal = Goal[Node](lambda node: node[0] == G.end)
    return shortest_path_length(G, G.start, goal, weight=G.weight)


def count_best_seats(s: str) -> int:
    G = Maze(s)
    goal = Goal[Node](lambda node: node[0] == G.end)
    seats = set()
    # TODO: would A* be faster? maybe not, because of dead ends
    for path in all_shortest_paths(G, G.start, goal, weight=G.weight):
        seats |= {p for p, _ in path}
    return len(seats)


if __name__ == "__main__":
    main(lowest_reindeer_score, count_best_seats)

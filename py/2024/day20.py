from aoc import main, progress
from aoc.graph import shortest_path_length
from aoc.plane import Grid


def count_cheats(s: str, target_savings: int, cheat_distance: int) -> int:
    G = Grid(s, drop="#")
    edges = {p: {n for n in G.neighbors(p) if n in G} for p in G}
    distance = shortest_path_length(edges, G.find("E"))

    rx = min(cheat_distance, G.width)
    cheat_offsets = {
        (G.offset(dx, dy), abs(dx) + abs(dy))
        for dx in range(-rx, rx + 1)
        for dy in range(-(cheat_distance - abs(dx)), cheat_distance - abs(dx) + 1)
    }

    cheats = 0
    for cur, dcur in progress(distance.items()):
        for v, dist in cheat_offsets:
            dn = distance.get(cur + v)
            if dn is not None and dcur - dn - dist >= target_savings:
                cheats += 1

    return cheats


if __name__ == "__main__":
    main(
        lambda s, target_savings: count_cheats(s, target_savings, 2),
        lambda s, target_savings: count_cheats(s, target_savings, 20),
    )

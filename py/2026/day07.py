from aoc import main
from aoc.coords import Point
from aoc.parse import all_numbers


def parse(s: str) -> dict[str, Point]:
    grid: dict[str, Point] = {}
    between: dict[str, tuple[str, str]] = {}
    relative: dict[str, tuple[int, int, str]] = {}

    for line in s.splitlines():
        name, _is, *rest = line.split()
        if rest[0] == "at":
            x, y = all_numbers(rest[1])
            grid[name] = (x, y)
        elif rest[0] == "between":
            between[name] = (rest[1], rest[3])
        else:
            x, y = all_numbers(rest[0])
            target = rest[2]
            relative[name] = (x, y, target)

    while between or relative:
        found_between = []
        for name in between:
            a, b = between[name]
            if a not in grid or b not in grid:
                continue
            x = (grid[a][0] + grid[b][0]) // 2
            y = (grid[a][1] + grid[b][1]) // 2
            grid[name] = (x, y)
            found_between.append(name)
        for name in found_between:
            between.pop(name)

        found_relative = []
        for name in relative:
            offx, offy, target = relative[name]
            if target not in grid:
                continue
            x = grid[target][0] + offx
            y = grid[target][1] + offy
            grid[name] = (x, y)
            found_relative.append(name)
        for name in found_relative:
            relative.pop(name)

        if not (found_between or found_relative):
            break

    return grid


def part1(grid: dict[str, Point]) -> str:
    x, y = grid["SHOVEL"]
    return f"{x},{y}"


def part2(s: str) -> str:
    known: dict[str, Point] = {}
    between: list[tuple[str, str, str]] = []
    relative: list[tuple[str, str, Point]] = []
    # between: dict[str, tuple[str, str]] = {}
    # relative: dict[str, tuple[int, int, str]] = {}

    # constraints = []
    # cc = defaultdict(list)

    for line in s.splitlines():
        name, _is, *rest = line.split()
        if rest[0] == "at":
            x, y = all_numbers(rest[1])
            known[name] = (x, y)
            # constraints.append(lambda g, name=name, x=x, y=y: g[name][0] == x and g[name][1] == y)
            # cc[name].append(lambda p, x=x, y=y: p[0] == x and p[1] == y)
        elif rest[0] == "between":
            between.append((name, rest[1], rest[3]))
            # between[name] = (rest[1], rest[3])
        else:
            x, y = all_numbers(rest[0])
            target = rest[2]
            # relative[name] = (x, y, target)
            relative.append((name, target, (x, y)))

    while "X" not in known:
        changed = False
        for a, b, c in between:
            missing_a = a not in known
            missing_b = b not in known
            missing_c = c not in known
            if sum([missing_a, missing_b, missing_c]) != 1:
                continue
            changed = True
            if missing_a:
                known[a] = ((known[b][0] + known[c][0]) // 2, (known[b][1] + known[c][1]) // 2)
            if missing_b:
                known[b] = ((known[a][0] * 2 - known[c][0]), (known[a][1] * 2 - known[c][1]))
            if missing_c:
                known[c] = ((known[a][0] * 2 - known[b][0]), (known[a][1] * 2 - known[b][1]))

        for a, b, (dx, dy) in relative:
            if a not in known and b in known:
                changed = True
                known[a] = known[b][0] + dx, known[b][1] + dy
            if b not in known and a in known:
                changed = True
                known[b] = known[a][0] - dx, known[a][1] - dy

        if not changed:
            break

    if "X" in known:
        x, y = known["X"]
        return f"{x},{y}"

    unknowns = set()
    for a, b, c in between:
        if a not in known:
            unknowns.add(a)
        if b not in known:
            unknowns.add(b)
        if c not in known:
            unknowns.add(c)
    for a, b, _ in relative:
        if a not in known:
            unknowns.add(a)
        if b not in known:
            unknowns.add(b)

    print(len(unknowns))
    col = {id: i for i, id in enumerate(unknowns)}
    return "unknown"


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(s),
    )

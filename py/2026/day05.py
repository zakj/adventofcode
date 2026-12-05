import re

from aoc import main
from aoc.parse import all_numbers, first_number


def parse(s: str):
    button_strs = re.split(r"] \[", s.strip().strip("[]"))
    return button_strs


def part1(buttons):
    print(buttons)
    values = {0}
    q = [(0, 0)]  # value, depth
    while q:
        v, d = q.pop()
        for b in buttons:
            if b == "bksp":
                nv = str(v)[:-1]
                nv = int(nv) if nv else 0
            elif b == "oct":
                nv = int(oct(v)[2:])
            elif re.fullmatch(r"\d", b):
                nv = int(str(v) + b)
            elif b.startswith("*"):
                nv = v * first_number(b)
            elif b.startswith("/"):
                nv = v // first_number(b)
            elif "->" in b:
                x, y = all_numbers(b)
                nv = int(str(v).replace(str(x), str(y)))
            else:
                raise ValueError(b)
            values.add(nv)
            if d < 2:
                q.append((nv, d + 1))

    print(values)
    return sum(values)


def part2(buttons):
    values = {0}
    q = [(0, 0)]  # value, depth
    while q:
        v, d = q.pop()
        for b in buttons:
            if b == "bksp":
                nv = str(v)[:-1]
                nv = int(nv) if nv else 0
            elif b == "oct":
                nv = int(oct(v)[2:])
            elif re.fullmatch(r"\d", b):
                nv = int(str(v) + b)
            elif b.startswith("*"):
                nv = v * first_number(b)
            elif b.startswith("/"):
                nv = v // first_number(b)
            elif "->" in b:
                x, y = all_numbers(b)
                nv = int(str(v).replace(str(x), str(y)))
            else:
                raise ValueError(b)
            if len(str(nv)) < 5 and nv not in values:
                values.add(nv)
                q.append((nv, d + 1))

    print(values)
    return sum(values)


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(parse(s)),
    )

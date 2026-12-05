import re
from functools import partial

from aoc import main


def press(v: int, n: str) -> int:
    return int(str(v) + n)


def multiply(v: int, n: int) -> int:
    return v * n


def divide(v: int, n: int) -> int:
    return v // n


def replace(v: int, x: str, y: str) -> int:
    return int(str(v).replace(x, y))


def to_oct(v: int) -> int:
    return int(oct(v)[2:])


def bksp(v: int) -> int:
    nv = str(v)[:-1]
    return int(nv) if nv else 0


def parse(s: str):
    button_strs = re.split(r"] \[", s.strip().strip("[]"))
    buttons = []
    for b in button_strs:
        if b == "bksp":
            buttons.append(bksp)
        elif b == "oct":
            buttons.append(to_oct)
        elif re.fullmatch(r"\d", b):
            buttons.append(partial(press, n=b))
        elif b.startswith("*"):
            buttons.append(partial(multiply, n=int(b[1:])))
        elif b.startswith("/"):
            buttons.append(partial(divide, n=int(b[1:])))
        elif "->" in b:
            x, y = b.split("->")
            buttons.append(partial(replace, x=x, y=y))
        else:
            raise ValueError(b)
    return buttons


def part1(buttons):
    values = {0}
    q = [(0, 0)]  # value, depth
    while q:
        v, d = q.pop()
        for b in buttons:
            nv = b(v)
            values.add(nv)
            if d < 2:
                q.append((nv, d + 1))
    return sum(values)


def part2(buttons):
    values = {0}
    q = [0]
    while q:
        v = q.pop()
        for b in buttons:
            nv = b(v)
            if len(str(nv)) < 5 and nv not in values:
                values.add(nv)
                q.append(nv)
    return sum(values)


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(parse(s)),
    )

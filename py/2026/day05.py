import re
from collections.abc import Callable
from functools import partial

from aoc import main

Button = Callable[[int], int]


def append(v: int, n: str) -> int:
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


def parse(s: str) -> list[Button]:
    button_strs = re.split(r"] \[", s.strip().strip("[]"))
    buttons = []
    for b in button_strs:
        if b == "bksp":
            buttons.append(bksp)
        elif b == "oct":
            buttons.append(to_oct)
        elif re.fullmatch(r"\d", b):
            buttons.append(partial(append, n=b))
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


def values_for_three_presses(buttons) -> int:
    values = {0}
    q = [(0, 0)]  # value, depth
    while q:
        v, d = q.pop()
        for press in buttons:
            nv = press(v)
            values.add(nv)
            if d < 2:
                q.append((nv, d + 1))
    return sum(values)


def all_values(buttons) -> int:
    values = {0}
    q = [0]
    while q:
        v = q.pop()
        for press in buttons:
            nv = press(v)
            if nv < 10000 and nv not in values:
                values.add(nv)
                q.append(nv)
    return sum(values)


if __name__ == "__main__":
    main(
        lambda s: values_for_three_presses(parse(s)),
        lambda s: all_values(parse(s)),
    )

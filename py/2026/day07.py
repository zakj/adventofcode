from dataclasses import dataclass
from typing import Literal

from aoc import main
from aoc.coords import Point, addp
from aoc.linalg import to_reduced_row_echelon_form
from aoc.parse import all_numbers, line_parser

Coeffs = tuple[dict[str, int], Point]


@dataclass(frozen=True)
class At:
    name: str
    p: Point


@dataclass(frozen=True)
class Between:
    name: str
    a: str
    b: str

    def to_coeffs(self) -> Coeffs:
        # name = (a + b) / 2
        # 2 * name = a + b
        # 2 * name - a - b = 0
        return {self.name: 2, self.a: -1, self.b: -1}, (0, 0)


@dataclass(frozen=True)
class Relative:
    name: str
    base: str
    offset: Point

    def to_coeffs(self) -> Coeffs:
        # name = base + offset
        # name - base = offset
        return {self.name: 1, self.base: -1}, self.offset


Pending = Between | Relative
Instruction = Pending | At


@line_parser
def parse(line: str) -> Instruction:
    match line.split():
        case name, "is", "at", p:
            x, y = all_numbers(p)
            return At(name, (x, y))
        case name, "is", "between", a, "and", b:
            return Between(name, a, b)
        case name, "is", offset, "from", base:
            dx, dy = all_numbers(offset)
            return Relative(name, base, (dx, dy))
        case _:
            raise ValueError(f"unmatched: {line}")


def point_str(p: Point) -> str:
    x, y = p
    return f"{x},{y}"


def propagate(items: list[Instruction]) -> tuple[dict[str, Point], list[Pending]]:
    known: dict[str, Point] = {item.name: item.p for item in items if isinstance(item, At)}
    pending: list[Pending] = [item for item in items if not isinstance(item, At)]
    while True:
        todo: list[Pending] = []
        for item in pending:
            match item:
                case Between(name, a, b):
                    if a in known and b in known:
                        d = addp(known[a], known[b])
                        known[name] = (d[0] // 2, d[1] // 2)
                    else:
                        todo.append(item)
                case Relative(name, base, offset):
                    if base in known:
                        known[name] = addp(known[base], offset)
                    else:
                        todo.append(item)
        if len(pending) == len(todo):
            break
        pending = todo

    return known, pending


def build_row(
    item: Pending, known: dict[str, Point], columns: dict[str, int], axis: Literal[0, 1]
) -> list[int]:
    amounts, constant = item.to_coeffs()
    row = [0] * len(columns)
    row.append(constant[axis])
    for name, amount in amounts.items():
        if name in known:
            row[-1] -= known[name][axis] * amount
        else:
            row[columns[name]] += amount
    return row


def solve_axis(
    pending: list[Pending],
    known: dict[str, Point],
    columns: dict[str, int],
    key: str,
    axis: Literal[0, 1],
) -> int:
    rref = to_reduced_row_echelon_form([build_row(item, known, columns, axis) for item in pending])
    col = columns[key]
    for row in rref:
        if row[col] == 1:
            amount = row[-1]
            if sum(1 for c in row[:-1] if c) != 1 or amount.denominator != 1:
                break
            return int(amount)
    raise ValueError(f"unable to find {key}")


def find_coords(items: list[Instruction], key: str) -> str:
    known, pending = propagate(items)
    if key in known:
        return point_str(known[key])

    columns: dict[str, int] = {}
    for item in pending:
        for name in item.to_coeffs()[0]:
            if name not in known and name not in columns:
                columns[name] = len(columns)
    if key not in columns:
        raise ValueError(f"{key} appears in no rules")

    return point_str(
        (solve_axis(pending, known, columns, key, 0), solve_axis(pending, known, columns, key, 1))
    )


if __name__ == "__main__":
    main(
        lambda s: find_coords(parse(s), "SHOVEL"),
        lambda s: find_coords(parse(s), "X"),
    )

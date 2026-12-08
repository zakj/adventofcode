from dataclasses import dataclass
from typing import Literal

from aoc import main
from aoc.coords import Point, addp
from aoc.linalg import mprint, to_reduced_row_echelon_form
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


Instruction = At | Between | Relative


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


def find_coords(items: list[Instruction], key: str) -> str:
    known: dict[str, Point] = {}

    while True:
        todo: list[Between | Relative] = []
        for item in items:
            match item:
                case At(name, p):
                    known[name] = p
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
        if len(items) == len(todo):
            break
        items = todo

    if key in known:
        return point_str(known[key])

    columns = {}
    for item in items:
        match item:
            case Between(name, a, b):
                columns.setdefault(name, len(columns))
                columns.setdefault(a, len(columns))
                columns.setdefault(b, len(columns))
            case Relative(name, base, _):
                columns.setdefault(name, len(columns))
                columns.setdefault(base, len(columns))

    def build_row(
        item: Between | Relative,
        known: dict[str, Point],
        columns: dict[str, int],
        axis: Literal[0] | Literal[1],
    ) -> list[int]:
        amounts, constant = item.to_coeffs()
        row = [0] * (len(columns))
        row.append(constant[axis])
        for name, amount in amounts.items():
            if name in known:
                row[-1] -= known[name][axis] * amount
            else:
                row[columns[name]] += amount
        return row

    x_matrix = []
    y_matrix = []
    for item in todo:
        x_matrix.append(build_row(item, known, columns, 0))
        y_matrix.append(build_row(item, known, columns, 1))

    x_rref = to_reduced_row_echelon_form(x_matrix)
    y_rref = to_reduced_row_echelon_form(y_matrix)
    x = next(int(row[-1]) for row in x_rref if row[columns[key]] == 1)
    y = next(int(row[-1]) for row in y_rref if row[columns[key]] == 1)
    return point_str((x, y))


if __name__ == "__main__":
    main(
        lambda s: find_coords(parse(s), "SHOVEL"),
        lambda s: find_coords(parse(s), "X"),
    )

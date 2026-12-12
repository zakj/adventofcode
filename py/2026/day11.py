from collections.abc import Callable
from functools import partial

from aoc import main
from aoc.parse import first_number, line_parser

Inst = Callable[[int], int]
Cond = Callable[[int], bool]


def lt(value: int, acc: int) -> bool:
    return acc < value


def gt(value: int, acc: int) -> bool:
    return acc > value


def add(value: int, acc: int) -> int:
    return acc + value


def sub(value: int, acc: int) -> int:
    return acc - value


def sub_from(value: int, acc: int) -> int:
    return value - acc


@line_parser
def parse(line: str) -> tuple[Inst, Cond | None]:
    cond = None
    if "if acc" in line:
        line, cond_s = line.split(" if acc ")
        if cond_s.startswith("<"):
            cond = partial(lt, first_number(cond_s))
        else:
            cond = partial(gt, first_number(cond_s))

    _, line = line.split(" = ")
    left, op, right = line.split()
    if op == "+":
        inst = partial(add, int(left if right == "acc" else right))
    elif left == "acc":
        inst = partial(sub, int(right))
    else:
        inst = partial(sub_from, int(left))

    return inst, cond


def part1(instructions: list[tuple[Inst, Cond | None]]) -> int:
    acc: int = 2026
    for inst, cond in instructions:
        if cond and not cond(acc):
            continue
        acc = inst(acc)
    return acc


def part2(instructions: list[tuple[Inst, Cond | None]]) -> int:
    count = 0
    for i in range(-10000000, 10000000):
        acc = i
        for inst, cond in instructions:
            if cond and not cond(acc):
                continue
            acc = inst(acc)
        if acc == 2026:
            count += 1
    return count


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(parse(s)),
    )

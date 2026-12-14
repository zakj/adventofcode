from typing import Literal

from aoc import main
from aoc.collections import Range
from aoc.parse import first_number, line_parser

Inst = tuple[Literal["+", "-", "rev-"], int]
Cond = tuple[str, int]
Rule = tuple[Inst, Cond | None]


@line_parser
def parse(line: str) -> Rule:
    cond = None
    if " if acc " in line:
        line, cond_s = line.split(" if acc ")
        cond = (cond_s[0], first_number(cond_s))

    _, line = line.split(" = ")
    left, op, right = line.split()
    if op == "+":
        inst = ("+", int(left if right == "acc" else right))
    elif left == "acc":
        inst = ("-", int(right))
    else:
        inst = ("rev-", int(left))

    return inst, cond


def check_cond(cond: Cond, acc: int) -> bool:
    op, val = cond
    return acc < val if op == "<" else acc > val


def location_id(instructions: list[Rule]) -> int:
    acc = 2026
    for (op, val), cond in instructions:
        if cond and not check_cond(cond, acc):
            continue
        if op == "+":
            acc += val
        elif op == "-":
            acc -= val
        else:
            acc = val - acc
    return acc


def undo(inst: Inst, r: Range) -> Range:
    op, val = inst
    if op == "+":
        return Range(r.start - val, r.end - val)
    elif op == "-":
        return Range(r.start + val, r.end + val)
    else:
        return Range(val - r.end, val - r.start)


def clip(r: Range, cond: Cond, ran: bool) -> Range | None:
    op, val = cond
    s, e = r.start, r.end
    match op, ran:
        case "<", True:
            clipped = Range(s, min(e, val - 1))
        case ">", True:
            clipped = Range(max(s, val + 1), e)
        case "<", False:
            clipped = Range(max(s, val), e)
        case ">", False:
            clipped = Range(s, min(e, val))
        case _:
            raise ValueError()
    return clipped if clipped.start <= clipped.end else None


def all_location_ids(instructions: list[Rule]) -> int:
    values = [Range(2026, 2026)]

    for inst, cond in reversed(instructions):
        before = [undo(inst, r) for r in values]
        if cond is None:
            values = before
        else:
            transformed = [clip(r, cond, ran=True) for r in before]
            unchanged = [clip(r, cond, ran=False) for r in values]
            values = Range.union(*[r for r in transformed + unchanged if r])

    return sum(len(r) for r in values)


if __name__ == "__main__":
    main(
        lambda s: location_id(parse(s)),
        lambda s: all_location_ids(parse(s)),
    )

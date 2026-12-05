from aoc import main


def fits(s: str, length: int) -> bool:
    pattern = ["?"] * length
    for i, c in enumerate(s):
        slot = i % length
        if c == "?":
            continue
        if pattern[slot] == "?":
            pattern[slot] = c
        elif pattern[slot] != c:
            return False
    return True


def required_instructions(lines: str) -> int:
    total = 0
    for line in lines.splitlines():
        for n in range(1, len(line) + 1):
            if fits(line, n):
                total += n
                break
    return total


if __name__ == "__main__":
    main(
        lambda s: required_instructions(s),
        lambda s: required_instructions(s.replace("\n", "")),
    )

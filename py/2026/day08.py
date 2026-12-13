from bisect import bisect_left

from aoc import main


def parse(s: str) -> tuple[str, int, int]:
    seed, start, length = [line.split()[-1] for line in s.splitlines()]
    return (seed, int(start), int(length))


def length_after(seed: str, n: int) -> int:
    return len(seed) + n * (n + 1) // 2


def char_at(seed: str, i: int) -> str:
    length = len(seed)
    while i >= length:
        n = bisect_left(range(i + 2), i + 1, key=lambda step: length_after(seed, step))
        offset = i - length_after(seed, n - 1)
        i = range(n - 1, n - 1 + n)[::-1][offset]
    return seed[i]


def extract_password(seed: str, start: int, length: int, start_offset=0) -> str:
    start += start_offset
    return "".join(char_at(seed, start - 1 + offset) for offset in range(length))


if __name__ == "__main__":
    main(
        lambda s: extract_password(*parse(s)),
        lambda s: extract_password(*parse(s), 100000000000000),
    )

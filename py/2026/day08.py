from aoc import main


def parse(s: str):
    values = [line.split()[-1] for line in s.splitlines()]
    return (values[0], int(values[1]), int(values[2]))


def part1(s):
    seed, start, length = s
    password = seed
    n = 1
    while len(password) < start + length:
        password = password + "".join(reversed(password[n - 1 : n - 1 + n]))
        n += 1
    return password[start - 1 : start - 1 + length]


def length_after(seed: str, n: int) -> int:
    return len(seed) + (n - 1) * n // 2


def search(low: int, high: int, pred: Callable[[int], bool]) -> int:
    while low < high - 1:
        x = (low + high) // 2
        if pred(x):
            high = x
        else:
            low = x
    return high


def part2(s):
    seed, start, length = s
    start += 100000000000000
    required_length = start + length
    last_step = search(
        1,
        required_length // 2,
        lambda n: length_after(seed, n) >= required_length,
    )
    print(last_step, length_after(seed, last_step))
    return "wip"


if __name__ == "__main__":
    main(
        lambda s: part1(parse(s)),
        lambda s: part2(parse(s)),
    )

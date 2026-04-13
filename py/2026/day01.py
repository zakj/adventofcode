from collections import Counter
from math import prod

from aoc import main
from aoc.parse import all_numbers


def parse(s: str) -> Counter:
    return Counter(all_numbers(s))


if __name__ == "__main__":
    main(
        lambda s: prod(n[0] for n in parse(s).most_common(3)),
        lambda s: prod(n[0] for n in parse(s).most_common()[-3:]),
    )

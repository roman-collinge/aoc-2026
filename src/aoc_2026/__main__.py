import sys
from pathlib import Path

from aoc_2026.days import DAYS


def main() -> None:
    day = int(sys.argv[1])
    puzzle_input = Path(f"inputs/day{day:02d}.txt").read_text()
    module = DAYS[day]
    print(f"Part 1: {module.part_1(puzzle_input)}")
    print(f"Part 2: {module.part_2(puzzle_input)}")


if __name__ == "__main__":
    main()

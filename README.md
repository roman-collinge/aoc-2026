# Advent of Code 2026 (Python)

Solutions to [Advent of Code 2026](https://adventofcode.com/2026). 

Python 3.14.
Managed with [uv](https://docs.astral.sh/uv/).

![CI](https://github.com/roman-collinge/aoc-2026/actions/workflows/ci.yml/badge.svg)

## Progress

| Day | Part 1 | Part 2 | Notes |
|-----|--------|--------|-------|
| 01  | ⬜     | ⬜     |       |
| 02  | ⬜     | ⬜     |       |
| 03  | ⬜     | ⬜     |       |
| 04  | ⬜     | ⬜     |       |
| 05  | ⬜     | ⬜     |       |
| 06  | ⬜     | ⬜     |       |
| 07  | ⬜     | ⬜     |       |
| 08  | ⬜     | ⬜     |       |
| 09  | ⬜     | ⬜     |       |
| 10  | ⬜     | ⬜     |       |
| 11  | ⬜     | ⬜     |       |
| 12  | ⬜     | ⬜     |       |

⭐ marks a part that passes its tests and has been submitted. Notes link to the matching entry in [NOTES.md](NOTES.md).

## Running a day

Install dependencies, then run a day by number:

```bash
uv sync
uv run aoc-2026 1
```

The runner reads `inputs/day01.txt`. Puzzle inputs are not included, per the [Advent of Code FAQs](https://adventofcode.com/2026/about#faq_copying) so you'd need to create that folder and add your own input. It's listed in `.gitignore`.

## Tests

```bash
uv run pytest
```

## Checks

```bash
uv run ruff format --check
uv run ruff check
uv run pytest
```

CI runs these three commands on every push and pull request. Merges to `main` are blocked until they pass.

## Layout

```
src/aoc_2026/
├── __main__.py      # runner: uv run aoc-2026 <day>
└── days/
    ├── __init__.py  # DAYS registry
    └── day01.py     # part_1 and part_2 for each day
tests/
inputs/              # puzzle inputs, not committed
NOTES.md             # notes on each day's puzzle
```

Each day module exposes `part_1(puzzle_input: str)` and `part_2(puzle_input: str)`, taking the raw input and returning the answer.

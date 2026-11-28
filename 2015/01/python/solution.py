import argparse
import os
from pathlib import Path

import adventofcode as aoc


class Solution201501(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def solve_level_1(self) -> str:
        floor = 0
        for char in self._input.text():
            floor += 1 if char == "(" else -1
        return str(floor)

    def solve_level_2(self) -> str:
        floor = 0
        for i, char in enumerate(self._input.text()):
            floor += 1 if char == "(" else -1
            if floor < 0:
                return str(i+1)
        raise RuntimeError("Invalid input")


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2015, 1)
    input = aoc.Input(root_dir / "input.txt")

    parser = argparse.ArgumentParser()
    parser.add_argument("-l", "--level", type=int, required=True, choices=[1, 2])
    parser.add_argument("-s", "--submit", action="store_true")
    args = parser.parse_args()

    solution = Solution201501(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level)

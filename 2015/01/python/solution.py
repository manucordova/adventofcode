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
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution201501(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

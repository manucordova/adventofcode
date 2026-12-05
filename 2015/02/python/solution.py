import os
from pathlib import Path

import adventofcode as aoc


class Solution201502(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def solve_level_1(self) -> str:
        total = 0
        for line in self._input.lines():
            a, b, c = map(int, line.split("x"))
            sides = [a * b, a * c, b * c]
            total += 2 * sum(sides) + min(sides)
        return str(total)

    def solve_level_2(self) -> str:
        total = 0
        for line in self._input.lines():
            sides = [int(num) for num in  line.split("x")]
            total += 2 * (sum(sides) - max(sides)) + sides[0] * sides[1] * sides[2]
        return str(total)


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2015, 2)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution201502(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

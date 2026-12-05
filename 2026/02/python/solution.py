import os
from pathlib import Path

import adventofcode as aoc


class Solution202602(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

        self._waypoints = "roygbv"

    def calculate_distance(self, instructions: str) -> int:
        distance = 0
        cur_wp = 0
        for instr in instructions:
            next_wp = self._waypoints.index(instr)
            increment = (next_wp - cur_wp) if next_wp > cur_wp else (len(self._waypoints) - (cur_wp - next_wp))
            distance += increment
            cur_wp = next_wp
        return distance

    def solve_level_1(self) -> str:
        return str(self.calculate_distance(self._input.text()))

    def solve_level_2(self) -> str:
        # Naive: a smarter algorithm would just count the number of each
        instructions = self._input.text()
        rearranged = ""
        for i in range(len(self._waypoints)):
            instr = self._waypoints[i if i == 0 else len(self._waypoints) - i]
            rearranged += instr * instructions.count(instr)

        return str(self.calculate_distance(rearranged))


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2026, 2)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution202602(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

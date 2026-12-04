import os
from pathlib import Path

import adventofcode as aoc


class Solution202604(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def solve_level_1(self) -> str:
        num_instr = 0
        for line in self._input.lines():
            # period = self.find_smallest_period(line)
            period = self.find_smallest_period(line)
            num_instr += period
        return str(num_instr)

    def solve_level_2(self) -> str:
        return str(self.find_smallest_period(self._input.text().replace("\n", "")))

    @staticmethod
    def find_smallest_period(code: str) -> int:
        n = len(code)
        for period in range(1, n+1):
            valid = True
            for i0 in range(period):
                if len({code[i] for i in range(i0, n, period) if code[i] != "?"}) > 1:
                    valid = False
                    break
            if valid:
                return period
        raise RuntimeError("No solution found")

    # More efficient in theory, but did not give a better runtime
    # This is only actually more efficient if the input is sparse
    # @staticmethod
    # def find_smallest_period_v2(code: str) -> int:
    #     num_colors = len({c for c in code if c != "?"})
    #     colors = [(i, c) for i, c in enumerate(code) if c != "?"]
    #     if num_colors < 2:
    #         return 1
    #     for period in range(num_colors, len(code)+1):
    #         known_colors = {}
    #         valid = True
    #         for i, c in colors:
    #             i0 = i % period
    #             if known_colors.get(i0, c) != c:
    #                 valid = False
    #                 break
    #             known_colors[i0] = c
    #         if valid:
    #             return period
    #     raise RuntimeError("No solution found")


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2026, 4)
    input = aoc.Input(root_dir / "input.txt")
    args = aoc.run_arguments()

    solution = Solution202604(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

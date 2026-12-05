import os
from pathlib import Path

import adventofcode as aoc


class Solution202601(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def get_sorted_items(self) -> list[tuple[int, int]]:
        counts = {}
        for item in map(int, self._input.lines()):
            if item not in counts:
                counts[item] = 0
            counts[item] += 1
        return sorted(counts.items(), key=lambda x: x[1])

    def solve_level_1(self) -> str:
        sorted_items = self.get_sorted_items()
        result = 1
        for i in range(3):
            result *= sorted_items[-1-i][0]
        return str(result)

    def solve_level_2(self) -> str:
        sorted_items = self.get_sorted_items()
        result = 1
        for i in range(3):
            result *= sorted_items[i][0]
        return str(result)


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2026, 1)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution202601(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

import os
from pathlib import Path

import adventofcode as aoc


class Solution201801(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def solve_level_1(self) -> str:
        freq = 0
        for change in self._input.lines():
            freq += (-1 if change[0] == "-" else 1) * (int(change[1:]))
        return str(freq)

    def solve_level_2(self) -> str:
        freq = 0
        history = {freq}
        while True:
            for change in self._input.lines():
                freq += (-1 if change[0] == "-" else 1) * (int(change[1:]))
                if freq in history:
                    return str(freq)
                history.add(freq)


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2018, 1)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution201801(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

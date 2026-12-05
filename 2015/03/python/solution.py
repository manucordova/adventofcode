import os
from pathlib import Path

import adventofcode as aoc


class Solution201503(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    @staticmethod
    def update_position(pos: tuple[int, int], direction: str):
        if direction == ">":
            return (pos[0] + 1, pos[1])
        if direction == "<":
            return (pos[0] - 1, pos[1])
        if direction == "^":
            return (pos[0], pos[1] + 1)
        if direction == "v":
            return (pos[0], pos[1] - 1)
        raise ValueError(f"Invalid direction: {direction}")

    def solve_level_1(self) -> str:
        pos = (0, 0)
        visited = set()
        visited.add(pos)
        for direction in self._input.text():
            pos = self.update_position(pos, direction)
            visited.add(pos)
        return str(len(visited))

    def solve_level_2(self) -> str:
        pos1 = (0, 0)
        pos2 = (0, 0)
        visited = set()
        visited.add(pos1)
        for i, direction in enumerate(self._input.text()):
            if i % 2 == 0:
                pos1 = self.update_position(pos1, direction)
                visited.add(pos1)
            else:
                pos2 = self.update_position(pos2, direction)
                visited.add(pos2)
        return str(len(visited))


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2015, 3)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution201503(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

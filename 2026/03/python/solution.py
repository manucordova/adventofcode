import os
from pathlib import Path

import adventofcode as aoc


class Solution202603(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    def get_trees(self):
        self.trees = {}
        for i, line in enumerate(self._input.lines()):
            js = [j for j, c in enumerate(line) if c == "#"]
            if len(js) > 0:
                self.trees[i] = {}
            for j in js:
                self.trees[i][j] = None

    def tree_exists(self, i, j):
        if i not in self.trees:
            return False
        return j in self.trees[i]

    def solve_level_1(self) -> str:
        squares = 0
        self.get_trees()
        for i0 in sorted(self.trees.keys()):
            js = sorted(self.trees[i0].keys())
            for j_idx, j0 in enumerate(js):
                for j1 in js[j_idx+1:]:
                    i1 = i0 + j1 - j0
                    if self.tree_exists(i0, j1) and self.tree_exists(i1, j0) and self.tree_exists(i1, j1):
                        squares += 1
        return str(squares)

    def is_square(self, i0, j0, length, shift):
        dx = length - shift
        dy = shift
        i1 = i0 + dx
        j1 = j0 + dy
        if not self.tree_exists(i1, j1):
            return False
        i2 = i1 + dy
        j2 = j1 - dx
        if not self.tree_exists(i2, j2):
            return False
        i3 = i2 - dx
        j3 = j2 - dy
        return self.tree_exists(i3, j3)

    def solve_level_2(self) -> str:
        squares = 0
        self.get_trees()
        for i0 in sorted(self.trees.keys()):
            for j0 in sorted(self.trees[i0].keys()):
                for length in range(1, self._input.shape()[0]):
                    for shift in range(length):
                        if self.is_square(i0, j0, length, shift):
                            squares += 1
        return str(squares)


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2026, 3)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution202603(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

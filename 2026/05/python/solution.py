import os
import re
from pathlib import Path

import adventofcode as aoc


class Solution202605(aoc.Solution):
    def __init__(self, date: aoc.Date, input: aoc.Input, root_dir: Path):
        super().__init__(date, input, root_dir)

    @classmethod
    def apply(cls, x: int, op: str) -> int:
        if op.isdigit():
            return 10 * x + int(op)
        if op.startswith("*"):
            return x * int(op[1:])
        if op.startswith("/"):
            return x // int(op[1:])
        if "->" in op:
            return int(str(x).replace(op[0], op[-1]))
        if op == "oct":
            return int(oct(x)[2:])
        if op == "bksp":
            return x // 10

        raise ValueError(f"Unknown operation: {op}")

    @classmethod
    def update_numbers(cls, numbers: set[int], ops: list[str]) -> set[int]:
        todo = numbers.copy()
        while len(todo) > 0:
            n = todo.pop()
            for op in ops:
                numbers.add(cls.apply(n, op))
        return numbers

    def solve_level_1(self) -> str:
        ops: list[str] = re.findall("\\[(.*?)\\]", self._input.text())
        max_ops = 3
        numbers = {0}
        for _ in range(max_ops):
            numbers = self.update_numbers(numbers, ops)
        return str(sum(numbers))

    def solve_level_2(self) -> str:
        ops: list[str] = re.findall("\\[(.*?)\\]", self._input.text())
        todo = {0}
        numbers = {0}
        while len(todo) > 0:
            n = todo.pop()
            for op in ops:
                result = self.apply(n, op)
                if result < 10000 and result not in numbers:
                        todo.add(result)
                        numbers.add(result)
        return str(sum(numbers))


if __name__ == "__main__":
    root_dir = Path(os.path.dirname(__file__)).parent
    date = aoc.Date(2026, 5)
    args = aoc.run_arguments()
    input = aoc.Input(path=root_dir / "input.txt") if args.input == "" else aoc.Input(content=args.input)

    solution = Solution202605(date, input, root_dir)

    if args.submit:
        solution.submit(args.level)
    else:
        solution.debug(args.level, args.repeat)

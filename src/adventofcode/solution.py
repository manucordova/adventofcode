import json
from abc import ABC, abstractmethod
from pathlib import Path
from time import time

from adventofcode.client import Client
from adventofcode.date import Date
from adventofcode.input import Input
from adventofcode.utils import write_file


class Solution(ABC):
    def __init__(self, date: Date, input: Input, root_dir: Path):
        self._date = date
        self._client = Client(date)
        self._root_dir = root_dir
        self._input = Input(self._root_dir / "input.txt")
        self._cached_solution = self._load_cached_solution()

    def debug(self, level: int, repeat: int):
        start = time()
        solution = self._run(level)
        for _ in range(repeat-1):
            self._run(level)
        stop = time()
        print(f"Solution: {solution} (runtime: {(stop - start) / repeat:.2e}s, {repeat} runs)")

    def submit(self, level: int):
        cached = self._cached_solution.get(str(level))
        if cached is not None:
            if self._run(level) == cached:
                print("Right (cached)")
            else:
                print("Wrong (cached)")
            return

        success, comment = self._client.post_answer(level, self._run(level))
        print(comment)
        if success:
            write_file(self._root_dir / "solution.json", self._client.fetch_solutions(), True)
            self._cached_solution = self._load_cached_solution()
            if level == 1:
                write_file(self._root_dir / "instructions.md", self._client.fetch_instructions(), True)

    def _run(self, level: int) -> str:
        if level == 1:
            return self.solve_level_1()
        if level == 2: return self.solve_level_2()
        raise ValueError(f"Invalid level: {level}")

    def _load_cached_solution(self) -> dict[str, str]:
        solution_path = self._root_dir / "solution.json"
        if not solution_path.exists():
            return {}
        with open(solution_path, "r") as fp:
            return json.load(fp)

    @abstractmethod
    def solve_level_1(self) -> str:
        ...

    @abstractmethod
    def solve_level_2(self) -> str:
        ...

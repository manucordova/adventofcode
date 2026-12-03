from pathlib import Path


class Input:
    def __init__(self, path: Path):
        if not path.exists():
            raise ValueError(f"Files does not exist: {path}")
        with open(path, "r") as fp:
            self._input = fp.read().strip()

    def text(self) -> str:
        return self._input

    def lines(self) -> list[str]:
        return self._input.split("\n")

    def shape(self) -> list[int]:
        return [self._input.count("\n") + 1, self._input.index("\n")]

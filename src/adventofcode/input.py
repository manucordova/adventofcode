from pathlib import Path


class Input:
    def __init__(self, path: Path | None = None, content: str | None = None):

        if path is None and content is None:
            raise ValueError("An input path or content is required")

        if path is not None and content is not None:
                raise ValueError("Only a path or content should be provided")

        if path is not None:
            self._input = self._load_file(path)
        if content is not None:
            self._input = content

    @staticmethod
    def _load_file(path: Path):
        if not path.exists():
            raise ValueError(f"Files does not exist: {path}")
        with open(path, "r") as fp:
            return fp.read().strip()

    def text(self) -> str:
        return self._input

    def lines(self) -> list[str]:
        return self._input.split("\n")

    def shape(self) -> list[int]:
        return [self._input.count("\n") + 1, self._input.index("\n")]

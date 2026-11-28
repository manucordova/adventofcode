from pathlib import Path

from adventofcode.date import Date

LANGUAGES = ["python"]
EXTENSIONS = {"python": "py"}


def get_canvas(date: Date, language: str):
    if language not in LANGUAGES:
        raise ValueError(f"Invalid language: {language}")
    path = Path(__file__).parent / "canvas" / f"{language}.txt"

    with open(path, "r") as fp:
        canvas = fp.read()
    return canvas.format(year=date.year, day=date.day, day_fmt=f"{date.day:02d}")

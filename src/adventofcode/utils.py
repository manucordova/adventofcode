import argparse
import datetime as dt
from pathlib import Path
from typing import Any

from adventofcode.canvas import EXTENSIONS, LANGUAGES, get_canvas
from adventofcode.client import Client
from adventofcode.date import Date


def initialize():
    parser = argparse.ArgumentParser(prog="aoc-init",
                                     description="Initialize an adventofcode puzzle")
    parser.add_argument("-y", "--year", type=int, help="Year of the puzzle")
    parser.add_argument("-d", "--day", type=int, help="Day of the puzzle")
    parser.add_argument("-p", "--path", type=str, default=".", help="Root directory to create the puzzle in")
    parser.add_argument("-l", "--language", type=str, default=LANGUAGES[0], choices=LANGUAGES, help="Language to solve the puzzle in")
    parser.add_argument("-o", "--overwrite", help="Overwrite existing files", action="store_true")
    args = parser.parse_args()

    date = _parse_date(args.year, args.day)
    client = Client(date)
    day_dir = Path(args.path) / f"{date.year}" / f"{date.day:02d}"
    solution_dir = day_dir / f"{args.language}"
    overwrite = args.overwrite

    day_dir.mkdir(parents=True, exist_ok=True)
    solution_dir.mkdir(exist_ok=True)

    write_file(day_dir / "input.txt", client.fetch_input(), overwrite)
    write_file(day_dir / "instructions.md", client.fetch_instructions(), overwrite)
    write_file(day_dir / "solution.json", client.fetch_solutions(), overwrite)

    solution_file = solution_dir / f"solution.{EXTENSIONS[args.language]}"
    if overwrite and not solution_file.exists():
        write_file(solution_file, get_canvas(date, args.language), overwrite)

def submit(date: Date, dir: Path, level: int, answer: Any) -> bool:

    client = Client(date)

    correct, comment = client.post_answer(level, str(answer))
    print(comment)
    if correct:
        pass
    return correct

def run_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("-l", "--level", type=int, required=True, choices=[1, 2], help="select the level to solve")
    parser.add_argument("-r", "--repeat", type=int, default=1, help="run the solution multiple time to assess timing")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-s", "--submit", action="store_true", help="submit the solution to the website")
    group.add_argument("-i", "--input", type=str, default="", help="run the solution on custom input")
    args = parser.parse_args()
    return args

def _parse_date(year, day):
    today = dt.datetime.now()
    if year is None and day is None and today.month == 12:
        year = today.year
        day = today.day

    if year is None or day is None:
        raise ValueError(f"Invalid date: {day}/{year}")

    return Date(year, day)

def write_file(path: Path, content: str, overwrite: bool):
    if path.exists() and not overwrite:
        print(f"File {path} already exists, skipping...")
        return
    with open(path, "w") as fp:
        fp.write(content)

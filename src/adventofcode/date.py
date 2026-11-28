import datetime as dt

from adventofcode.error import InvalidDateError


class Date:
    cur_date = dt.date.today()
    min_year = 2015
    max_year = cur_date.year
    min_day = 1
    max_day = 25

    def __init__(self, year: int, day: int):
        self._validate_date(year, day)
        self.year = year
        self.day = day

    def _validate_date(self, year: int, day: int):
        """Check that the year and day are valid.

        Parameters
        ----------
        year : int
            Requested year of the challenge.
        day : int
            Requested day of the challenge.

        Raises
        ------
        InvalidDateError
            If the requested date is invalid.
        """

        if year < self.min_year:
            raise InvalidDateError(f"There was no aoc challenge before {self.min_year}")

        if year > self.max_year:
            raise InvalidDateError(
                f"The requested year is in the future! We are still in {self.max_year}"
            )

        if day < self.min_day or day > self.max_day:
            raise InvalidDateError(f"Invalid day: {day}")

        if year == self.max_year and (self.cur_date.month < 12 or day > self.cur_date.day):
            raise InvalidDateError(f"Day {day} has not come yet")

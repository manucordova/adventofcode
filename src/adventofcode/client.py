import os
import re

import requests as req

from adventofcode.date import Date
from adventofcode.error import TokenError, UnexpectedResponseError, WrongLevelError

TEXT_INCORRECT = "That's not the right answer"
TEXT_CORRECT = "That's the right answer"
TEXT_TIMEOUT = "You gave an answer too recently"
TEXT_SOLVED = "You don't seem to be solving the right level"

SOLUTION_TEXT = "Your puzzle answer was"

class Client:
    def __init__(self, date: Date):
        """HTTP client for the adventofcode website.
        Retrieves puzzle instructions and input, submits and verifies answers.

        Parameters
        ----------
        date : Date
            Date of the puzzle to solve.
        """
        self._base_url = f"https://adventofcode.com/{date.year}/day/{date.day}"

        self._token = os.environ.get("AOC_SESSION_TOKEN", "N/A")
        if self._token == "N/A":
            raise TokenError("AOC session token not found (environment variable: AOC_SESSION_TOKEN)")

    def fetch_instructions(self) -> str:
        """Fetch the instructions for the puzzle.

        Returns
        -------
        str
            The puzzle instructions.
        """
        content = self._fetch_content(self._instr_url())
        return "".join(self._get_tag(content, "article"))

    def fetch_input(self) -> str:
        """Fetch the input for the puzzle.

        Returns
        -------
        str
            The puzzle input.
        """
        return self._fetch_content(self._input_url())

    def post_answer(self, level: int, answer: str) -> tuple[bool, str]:
        """Post an answer and verifies it.

        Parameters
        ----------
        level : int
            Level to solve.
        answer : str
            Answer to submit.

        Returns
        -------
        bool
            Whether the answer was verifiable and correct.
        str
            Comments about verifiability and correctness.
        """

        if level not in [1, 2]:
            raise WrongLevelError(f"Invalid level: {level}")

        response = req.post(
            self._answer_url(),
            data={"level": str(level), "answer": answer},
            cookies={"session": self._token},
        )
        content = self._decode_response(response)
        verdict = "".join(self._get_tag(content, "article"))

        if TEXT_CORRECT in verdict:
            return True, "Right"

        if TEXT_INCORRECT in verdict:
            return False, "Wrong"

        if TEXT_TIMEOUT in verdict:
            match = re.match(".*?You have (.*?) left.*?", verdict)
            timeout_text = "Timeout unknown" if match is None else f"Timeout ({match.group(1)})"
            return False, timeout_text

        if TEXT_SOLVED in verdict:
            expected_answer = self._fetch_solution(level)
            if expected_answer is None:
                return False, "Expected answer could not be retrieved"

            result = answer == expected_answer
            return result, "Right (already solved)" if result else "Wrong (already solved)"

        raise UnexpectedResponseError(f"Unexpected answer submission response: {verdict}")

    def _instr_url(self) -> str:
        return self._base_url

    def _input_url(self):
        return f"{self._base_url}/input"

    def _answer_url(self):
        return f"{self._base_url}/answer"

    def _fetch_solution(self, level: int) -> str | None:
        instructions = self._fetch_content(self._instr_url())
        paragraphs = self._get_tag(instructions, "p")
        solution_paragraph = list(filter(lambda p: SOLUTION_TEXT in p, paragraphs))
        if len(solution_paragraph) < level:
            return None
        solutions = self._get_tag(solution_paragraph[level - 1], "code", keep_tag=False)
        if len(solutions) != 1:
            raise UnexpectedResponseError(f"Non-unique solution: {solutions}")
        return solutions[0]

    def _fetch_content(self, url: str) -> str:
        response = req.get(url, cookies={"session": self._token})
        return self._decode_response(response)

    @staticmethod
    def _decode_response(response: req.Response) -> str:
        if response.status_code != 200:
            raise UnexpectedResponseError()
        return response.content.decode()

    @staticmethod
    def _get_tag(content: str, tag: str, keep_tag: bool = True) -> list[str]:
        matches = re.findall(f"<{tag}[>| .*?>].*?</{tag}>", content, re.DOTALL)
        if len(matches) == 0:
            raise ValueError(f"Tag <{tag}> does not exist in the content.")

        if not keep_tag:
            matches = [re.match(f"<{tag}[>| .*?>](.*?)</{tag}>", m, re.DOTALL).group(1) for m in matches]

        return matches

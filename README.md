# adventofcode

Helper library, templates, and solutions for [Advent of code](https://adventofcode.com)

## Usage

TBA

## Disclaimer

This library does follow the automation guidelines on the [/r/adventofcode community wiki](https://www.reddit.com/r/adventofcode/wiki/faqs/automation):

- Requests to the website are triggered manually. Running a solution needs a specific flag to submit it. Without it, the solution is only printed and no request goes out.
- Requests are throttled to 10 requests within the last 10 minutes, see [Throttle](src/adventofcode/throttle.py)
- Inputs and instructions are downloaded once using the `aoc-init` command, and saved as local files. The instructions are only reloaded when submitting a correct, not already solved solution for part 1 of a puzzle in order to retrieve the instructions for part 2.
- Once a puzzle is solved, its solution is saved locally so each subsequent submission does not trigger a request.
- The User-Agent header in [Client](src/adventofcode/client.py#L29) points to this repo and to my contact informations.

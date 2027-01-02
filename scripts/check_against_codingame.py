"""Check every puzzle's test cases and README against the CodinGame website."""


import html
import importlib
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path

FILE_URL = "https://static.codingame.com/servlet/fileservlet?id="
REPO_ROOT = Path(__file__).parent.parent
SERVICES_URL = "https://www.codingame.com/services/"
TIMEOUT_SECONDS = 30


class CodinGameError(Exception):
    """CodinGame could not be reached or answered in an unexpected way."""


@dataclass(frozen = True)
class SiteCase:
    """One test case as CodinGame serves it, where a game-loop puzzle has no output."""

    input_text: str
    name: str
    output_text: str


@dataclass(frozen = True)
class SitePuzzle:
    """One puzzle's test cases and its description in HTML."""

    cases: list[SiteCase]
    statement: str


def _check_puzzle(*, folder: Path) -> list[str]:
    """Compare one puzzle folder with the website."""

    site_puzzle = _fetch_puzzle(puzzle = folder.name)
    problems = [
        *check_cases(
            cases = _load_cases(folder = folder),
            puzzle = folder.name,
            site_cases = site_puzzle.cases,
        ),
        *check_readme(
            readme = (folder / "README.md").read_text(),
            statement = site_puzzle.statement,
        ),
    ]
    return [f"{folder.name}: {problem}" for problem in problems]


def _download(*, request: urllib.request.Request) -> str:
    """Send a request and return the text of the response."""

    try:
        with urllib.request.urlopen(request, timeout = TIMEOUT_SECONDS) as response:
            return response.read().decode()
    except OSError as error:
        raise CodinGameError(
            f"Could not download {request.full_url!r}: {error}") from error


def _fetch_puzzle(*, puzzle: str) -> SitePuzzle:
    """Read a puzzle from an anonymous CodinGame session without running any code in it."""

    try:
        session = _post(
            body = [None, puzzle.replace("_", "-"), False],
            service = "Puzzle/generateSessionFromPuzzlePrettyId",
        )
        test_session = _post(
            body = [session["handle"]],
            service = "TestSession/startTestSession",
        )
        question = test_session["currentQuestion"]["question"]
        cases = [
            SiteCase(
                input_text = _download(request = urllib.request.Request(
                    f"{FILE_URL}{case['inputBinaryId']}")),
                name = case["label"],
                output_text = _download(request = urllib.request.Request(
                    f"{FILE_URL}{case['outputBinaryId']}")),
            )
            for case in question["testCases"]
        ]
        return SitePuzzle(cases = cases, statement = question["statement"])
    except (KeyError, TypeError, ValueError) as error:
        raise CodinGameError(
            f"CodinGame's answer for {puzzle!r} has changed: {error!r}") from error


def _join_lines(*, values: list) -> str:
    """Put each value on its own line, ignoring blank lines at the end."""

    return "\n".join(str(value) for value in values).rstrip("\n")


def _load_cases(*, folder: Path) -> list:
    """Import the list of cases from a puzzle's test file."""

    sys.path.insert(0, str(folder))
    return getattr(importlib.import_module(f"test_{folder.name}"), f"{folder.name.upper()}_CASES")


def _matches_input(*, fields: dict, puzzle: str, site_input: str) -> bool:
    """Compare a case's fields with the website's input, which holds only the starting setup of a game-loop puzzle."""

    site_lines = site_input.rstrip("\n").split("\n")

    if (puzzle == "ascii_art"):
        values = [
            fields["width"],
            fields["height"],
            fields["text"],
            *fields["provided_alphabet"],
        ]
    elif (puzzle == "defibrillators"):
        values = [
            fields["longitude"],
            fields["latitude"],
            len(fields["defibrillator_lines"]),
            *fields["defibrillator_lines"],
        ]
    elif (puzzle == "horse_racing_duals"):
        values = [fields["horse_count"], *fields["strengths"]]
    elif (puzzle == "mime_type"):
        values = [
            len(fields["associations"]),
            len(fields["file_names"]),
            *fields["associations"],
            *fields["file_names"],
        ]
    elif (puzzle == "onboarding"):
        # Each line after the first starts with a ship's name and each ship is shot once
        site_ships = [line.split()[0] for line in site_lines[1:]]
        return sorted(site_ships) == sorted(fields["expected"])
    elif (puzzle == "power_of_thor_episode_1"):
        _, _, light_x, light_y, _, thor_x, thor_y = [
            int(number) for number in site_input.split()]
        return [light_x, light_y, thor_x, thor_y] == [
            fields["light_x"],
            fields["light_y"],
            fields["initial_thor_x"],
            fields["initial_thor_y"],
        ]
    elif (puzzle == "temperatures"):
        values = [fields["reading_count"], fields["readings"]]
    elif (puzzle == "the_descent"):
        turns = _play_descent(shots = fields["expected"], site_lines = site_lines)
        return turns == fields["turns"]
    elif (puzzle == "there_is_no_spoon_episode_1"):
        if ((fields["height"] != len(site_lines)) or (fields["width"] != len(site_lines[0]))):
            return False
        values = fields["lines"]
    elif (puzzle == "unary"):
        values = [fields["message"]]
    else:
        raise NotImplementedError(
            f"Add the input layout of {puzzle!r} to _matches_input")

    return _join_lines(values = values) == site_input.rstrip("\n")


def _play_descent(*, shots: list[int], site_lines: list[str]) -> list[list[int]]:
    """List the mountain heights before each shot, where a shot removes a mountain's first layer."""

    # The first line is the ship's altitude and each other line holds the layers of one mountain
    mountains = [[int(layer) for layer in line.split()] for line in site_lines[1:]]
    turns = []

    for shot in shots:
        turns.append([sum(layers) for layers in mountains])
        mountains[shot] = mountains[shot][1:]

    return turns


def _post(*, body: list, service: str) -> dict:
    """Call one of the services CodinGame's own pages use, which are not documented."""

    request = urllib.request.Request(
        f"{SERVICES_URL}{service}",
        data = json.dumps(body).encode(),
        headers = {"Content-Type": "application/json"},
    )
    return json.loads(_download(request = request))


def _split_words(*, text: str) -> list[str]:
    """Split text into lowercase words, numbers and comparison signs, ignoring other punctuation."""

    return re.findall(r"(?<!\w)-\d+|\w+|[<≤≥>]", text.lower())


def _strip_html(*, statement: str) -> str:
    """Turn a description into plain text, leaving out the comments the website does not show."""

    visible = re.sub(r"<!--.*?-->", "", statement, flags = re.DOTALL)
    separated = re.sub(r"</?(br|div|h\d|li|p|pre|td|tr|ul)\b[^>]*>", "\n", visible)
    return html.unescape(re.sub(r"<[^>]+>", "", separated))


def _strip_markdown(*, readme: str) -> str:
    """Turn a README into plain text, leaving out its title and images."""

    body = re.sub(r"\A# .*\n", "", readme)
    return re.sub(r"!\[[^\]]*\]\([^)]*\)", "", body)


def check_cases(*, cases: list, puzzle: str, site_cases: list[SiteCase]) -> list[str]:
    """List every way a puzzle's test cases differ from the website's."""

    names = [case.name for case in cases]
    site_names = [site_case.name for site_case in site_cases]

    if (names != site_names):
        return [f"the cases are {names} but CodinGame has {site_names}"]

    problems = []

    for case, site_case in zip(cases, site_cases, strict = True):
        if not (_matches_input(fields = vars(case), puzzle = puzzle, site_input = site_case.input_text)):
            problems.append(f"the input of {case.name!r} differs")
        expected = case.expected if (isinstance(case.expected, list)) else [
            case.expected]
        site_output = site_case.output_text.rstrip("\n")
        if (site_output and _join_lines(values = expected) != site_output):
            problems.append(f"the expected output of {case.name!r} differs")

    return problems


def check_readme(*, readme: str, statement: str) -> list[str]:
    """List every wording difference between a README and the website's description."""

    words = _split_words(text = _strip_markdown(readme = readme))
    site_words = _split_words(text = _strip_html(statement = statement))
    matcher = SequenceMatcher(a = words, autojunk = False, b = site_words)
    problems = []

    for operation, start, end, site_start, site_end in matcher.get_opcodes():
        if (operation != "equal"):
            context = " ".join(words[max(start - 4, 0):start])
            ours = " ".join(words[start:end])
            theirs = " ".join(site_words[site_start:site_end])
            problems.append(
                f"after {context!r} the README has {ours!r} but CodinGame has {theirs!r}")

    return problems


def main() -> int:
    folders = sorted(path.parent for path in REPO_ROOT.glob("*_puzzles/*/README.md"))

    try:
        with ThreadPoolExecutor(max_workers = 4) as pool:
            checks = [pool.submit(_check_puzzle, folder = folder) for folder in folders]
            problems = [problem for check in checks for problem in check.result()]
    except CodinGameError as error:
        print(f"Could not check the puzzles. {error}", file = sys.stderr)
        return 2

    for problem in problems:
        print(problem)

    print(f"Checked {len(folders)} puzzles and found {len(problems)} differences")
    return 1 if (problems) else 0


if __name__ == "__main__":
    raise SystemExit(main())

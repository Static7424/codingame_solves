"""Tests for the check against the CodinGame website."""


from dataclasses import dataclass

import pytest
from check_against_codingame import SiteCase, check_cases, check_readme


@dataclass(frozen = True)
class MessageCase:
    """A case shaped like the ones in the unary tests."""

    expected: str
    message: str
    name: str


@dataclass(frozen = True)
class MountainCase:
    """A case shaped like the ones in the tests for The Descent."""

    expected: list[int]
    name: str
    turns: list[list[int]]


@dataclass(frozen = True)
class CheckCasesCase:
    """One puzzle's cases, the website's cases and the differences between them."""

    cases: list
    expected: list[str]
    name: str
    puzzle: str
    site_cases: list[SiteCase]


@dataclass(frozen = True)
class CheckReadmeCase:
    """One README, the website's description and the differences between them."""

    expected: list[str]
    name: str
    readme: str
    statement: str


CHECK_CASES_CASES = [
    CheckCasesCase(
        cases = [MessageCase(expected = "0 0", message = "C", name = "Character C")],
        expected = [],
        name = "Same case",
        puzzle = "unary",
        site_cases = [
            SiteCase(input_text = "C\n", name = "Character C", output_text = "0 0\n"),
        ],
    ),
    CheckCasesCase(
        cases = [
            MessageCase(expected = "0 0", message = "C", name = "Single character"),
        ],
        expected = ["the cases are ['Single character'] but CodinGame has ['Character C']"],
        name = "Renamed case",
        puzzle = "unary",
        site_cases = [
            SiteCase(input_text = "C\n", name = "Character C", output_text = "0 0\n"),
        ],
    ),
    CheckCasesCase(
        cases = [MessageCase(expected = "0 0", message = "C", name = "Character C")],
        expected = [
            "the input of 'Character C' differs",
            "the expected output of 'Character C' differs",
        ],
        name = "Changed input and output",
        puzzle = "unary",
        site_cases = [
            SiteCase(input_text = "D\n", name = "Character C", output_text = "0 00\n"),
        ],
    ),
    CheckCasesCase(
        cases = [
            MountainCase(
                expected = [1, 0, 1],
                name = "Two mountains",
                turns = [[3, 5], [3, 2], [0, 2]],
            ),
        ],
        expected = [],
        name = "Same turns",
        puzzle = "the_descent",
        site_cases = [
            SiteCase(
                input_text = "10\n3\n3 2\n",
                name = "Two mountains",
                output_text = "",
            ),
        ],
    ),
    CheckCasesCase(
        cases = [
            MountainCase(
                expected = [1, 0, 1],
                name = "Two mountains",
                turns = [[3, 5], [3, 1], [0, 1]],
            ),
        ],
        expected = ["the input of 'Two mountains' differs"],
        name = "Changed turns",
        puzzle = "the_descent",
        site_cases = [
            SiteCase(
                input_text = "10\n3\n3 2\n",
                name = "Two mountains",
                output_text = "",
            ),
        ],
    ),
]
CHECK_README_CASES = [
    CheckReadmeCase(
        expected = [],
        name = "Same words with different formatting",
        readme = "# Puzzle\n\n## The Goal\n\n![image](https://example.com/1.png)\n\n- Use `N` numbers\n",
        statement = "<h2>The goal</h2><!-- Hidden --><ul><li>Use <var>N</var> numbers.</li></ul>",
    ),
    CheckReadmeCase(
        expected = ["after '0' the README has '<' but CodinGame has '≤'"],
        name = "Changed limit",
        readme = "# Puzzle\n\n0 < `N` < 40\n",
        statement = "<div>0 &le; <var>N</var> &lt; 40</div>",
    ),
    CheckReadmeCase(
        expected = ["after 'the goal' the README has '' but CodinGame has 'example 1'"],
        name = "Missing section",
        readme = "# Puzzle\n\n## The Goal\n",
        statement = "<h2>The Goal</h2><h2>Example</h2><pre>1</pre>",
    ),
]


class TestCheckCases:
    """Tests for check_cases."""

    @pytest.mark.parametrize("case", argvalues = CHECK_CASES_CASES, ids = [case.name for case in CHECK_CASES_CASES])
    def test_matches_expected(self, case: CheckCasesCase) -> None:
        assert check_cases(
            cases = case.cases,
            puzzle = case.puzzle,
            site_cases = case.site_cases,
        ) == case.expected


class TestCheckReadme:
    """Tests for check_readme."""

    @pytest.mark.parametrize("case", argvalues = CHECK_README_CASES, ids = [case.name for case in CHECK_README_CASES])
    def test_matches_expected(self, case: CheckReadmeCase) -> None:
        assert check_readme(
            readme = case.readme,
            statement = case.statement,
        ) == case.expected

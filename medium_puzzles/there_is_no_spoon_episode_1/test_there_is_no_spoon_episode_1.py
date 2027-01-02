"""Tests for the CodinGame puzzle There is No Spoon - Episode 1."""


from dataclasses import dataclass

import pytest
from there_is_no_spoon_episode_1 import there_is_no_spoon_episode_1


@dataclass(frozen = True)
class ThereIsNoSpoonEpisode1Case:
    """One grid and the neighbours of each of its nodes."""

    expected: list[str]
    height: int
    lines: list[str]
    name: str
    width: int


THERE_IS_NO_SPOON_EPISODE_1_CASES = [
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 1 0 0 1",
            "1 0 -1 -1 -1 -1",
            "0 1 -1 -1 -1 -1",
        ],
        height = 2,
        lines = [
            "00",
            "0.",
        ],
        name = "Example",
        width = 2,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 2 0 -1 -1",
            "2 0 4 0 -1 -1",
            "4 0 -1 -1 -1 -1",
        ],
        height = 1,
        lines = [
            "0.0.0",
        ],
        name = "Horizontal",
        width = 5,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 -1 -1 0 1",
            "0 1 -1 -1 0 2",
            "0 2 -1 -1 0 3",
            "0 3 -1 -1 -1 -1",
        ],
        height = 4,
        lines = [
            "0",
            "0",
            "0",
            "0",
        ],
        name = "Vertical",
        width = 1,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 2 0 0 2",
            "2 0 -1 -1 2 2",
            "0 2 2 2 -1 -1",
            "2 2 -1 -1 -1 -1",
        ],
        height = 3,
        lines = [
            "0.0",
            "...",
            "0.0",
        ],
        name = "Square",
        width = 3,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 1 0 -1 -1",
            "1 0 2 0 1 1",
            "2 0 -1 -1 -1 -1",
            "1 1 -1 -1 1 2",
            "1 2 -1 -1 -1 -1",
        ],
        height = 3,
        lines = [
            "000",
            ".0.",
            ".0.",
        ],
        name = "T",
        width = 3,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 -1 -1 -1 -1",
            "1 1 -1 -1 -1 -1",
            "2 2 -1 -1 -1 -1",
            "3 3 -1 -1 -1 -1",
        ],
        height = 4,
        lines = [
            "0...",
            ".0..",
            "..0.",
            "...0",
        ],
        name = "Diagonal",
        width = 4,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "0 0 1 0 0 1",
            "1 0 3 0 1 2",
            "3 0 -1 -1 3 1",
            "0 1 2 1 0 3",
            "2 1 3 1 2 3",
            "3 1 -1 -1 3 2",
            "1 2 3 2 1 3",
            "3 2 -1 -1 -1 -1",
            "0 3 1 3 -1 -1",
            "1 3 2 3 -1 -1",
            "2 3 -1 -1 -1 -1",
        ],
        height = 4,
        lines = [
            "00.0",
            "0.00",
            ".0.0",
            "000.",
        ],
        name = "Complex",
        width = 4,
    ),
    ThereIsNoSpoonEpisode1Case(
        expected = [
            "2 0 -1 -1 2 2",
            "2 2 4 2 2 4",
            "4 2 6 2 4 4",
            "6 2 -1 -1 -1 -1",
            "0 4 2 4 -1 -1",
            "2 4 4 4 -1 -1",
            "4 4 -1 -1 4 6",
            "4 6 -1 -1 -1 -1",
        ],
        height = 7,
        lines = [
            "..0....",
            ".......",
            "..0.0.0",
            ".......",
            "0.0.0..",
            ".......",
            "....0..",
        ],
        name = "Shuriken",
        width = 7,
    ),
]


class TestThereIsNoSpoonEpisode1:
    """Tests for there_is_no_spoon_episode_1."""

    @pytest.mark.parametrize("case", argvalues = THERE_IS_NO_SPOON_EPISODE_1_CASES, ids = [case.name for case in THERE_IS_NO_SPOON_EPISODE_1_CASES])
    def test_matches_expected(self, case: ThereIsNoSpoonEpisode1Case) -> None:
        assert there_is_no_spoon_episode_1(
            height = case.height,
            lines = case.lines,
            width = case.width,
        ) == case.expected

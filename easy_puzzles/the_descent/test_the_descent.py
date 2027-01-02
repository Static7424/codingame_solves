"""Tests for the CodinGame puzzle The Descent."""


from dataclasses import dataclass

import pytest
from the_descent import the_descent


@dataclass(frozen = True)
class TheDescentCase:
    """The mountain heights in each turn of one game and the mountain to shoot in each."""

    expected: list[int]
    name: str
    turns: list[list[int]]


THE_DESCENT_CASES = [
    TheDescentCase(
        expected = [0, 1, 2, 3, 4, 5, 6, 7],
        name = "Descending mountains",
        turns = [
            [9, 8, 7, 6, 5, 4, 3, 2],
            [0, 8, 7, 6, 5, 4, 3, 2],
            [0, 0, 7, 6, 5, 4, 3, 2],
            [0, 0, 0, 6, 5, 4, 3, 2],
            [0, 0, 0, 0, 5, 4, 3, 2],
            [0, 0, 0, 0, 0, 4, 3, 2],
            [0, 0, 0, 0, 0, 0, 3, 2],
            [0, 0, 0, 0, 0, 0, 0, 2],
        ],
    ),
    TheDescentCase(
        expected = [0, 1, 2, 4, 5, 7, 3, 6],
        name = "Scattered mountains",
        turns = [
            [9, 8, 7, 3, 6, 5, 2, 4],
            [0, 8, 7, 3, 6, 5, 2, 4],
            [0, 0, 7, 3, 6, 5, 2, 4],
            [0, 0, 0, 3, 6, 5, 2, 4],
            [0, 0, 0, 3, 0, 5, 2, 4],
            [0, 0, 0, 3, 0, 0, 2, 4],
            [0, 0, 0, 3, 0, 0, 2, 0],
            [0, 0, 0, 0, 0, 0, 2, 0],
        ],
    ),
    TheDescentCase(
        expected = [5, 2, 1, 3, 2, 3, 1, 6],
        name = "Strong mountains 1",
        turns = [
            [0, 6, 7, 5, 0, 8, 1, 0],
            [0, 6, 7, 5, 0, 0, 1, 0],
            [0, 6, 4, 5, 0, 0, 1, 0],
            [0, 2, 4, 5, 0, 0, 1, 0],
            [0, 2, 4, 3, 0, 0, 1, 0],
            [0, 2, 0, 3, 0, 0, 1, 0],
            [0, 2, 0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 1, 0],
        ],
    ),
    TheDescentCase(
        expected = [5, 1, 7, 3, 5, 1, 1, 3],
        name = "Strong mountains 2",
        turns = [
            [0, 6, 0, 5, 0, 8, 0, 6],
            [0, 6, 0, 5, 0, 5, 0, 6],
            [0, 4, 0, 5, 0, 5, 0, 6],
            [0, 4, 0, 5, 0, 5, 0, 0],
            [0, 4, 0, 2, 0, 5, 0, 0],
            [0, 4, 0, 2, 0, 0, 0, 0],
            [0, 2, 0, 2, 0, 0, 0, 0],
            [0, 0, 0, 2, 0, 0, 0, 0],
        ],
    ),
    TheDescentCase(
        expected = [3, 3, 3, 3, 3],
        name = "One mountain",
        turns = [
            [0, 0, 0, 8, 0, 0, 0, 0],
            [0, 0, 0, 7, 0, 0, 0, 0],
            [0, 0, 0, 6, 0, 0, 0, 0],
            [0, 0, 0, 5, 0, 0, 0, 0],
            [0, 0, 0, 4, 0, 0, 0, 0],
        ],
    ),
]


class TestTheDescent:
    """Tests for the_descent."""

    @pytest.mark.parametrize("case", argvalues = THE_DESCENT_CASES, ids = [case.name for case in THE_DESCENT_CASES])
    def test_matches_expected(self, case: TheDescentCase) -> None:
        assert [the_descent(mountains = mountains)
                for mountains in case.turns] == case.expected

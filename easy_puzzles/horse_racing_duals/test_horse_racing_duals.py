"""Tests for the CodinGame puzzle Horse-racing Duals."""


from dataclasses import dataclass
from pathlib import Path

import pytest
from horse_racing_duals import horse_racing_duals


def __read_many_horses() -> list[int]:
    """Read CodinGame's input for "Many horses", which is the number of horses then each strength."""

    path = Path(__file__).parent / "data" / "many_horses.txt"
    return [int(line) for line in path.read_text().splitlines()]


@dataclass(frozen = True)
class HorseRacingDualsCase:
    """The strengths of some horses and the smallest difference between two of them."""

    expected: int
    horse_count: int
    name: str
    strengths: list[int]


MANY_HORSES = __read_many_horses()
HORSE_RACING_DUALS_CASES = [
    HorseRacingDualsCase(
        expected = 1,
        horse_count = 3,
        name = "Simple case",
        strengths = [5, 8, 9],
    ),
    HorseRacingDualsCase(
        expected = 1,
        horse_count = 10,
        name = "Horses in any order",
        strengths = [5, 15, 17, 3, 8, 11, 28, 6, 55, 7],
    ),
    HorseRacingDualsCase(
        expected = 47,
        horse_count = MANY_HORSES[0],
        name = "Many horses",
        strengths = MANY_HORSES[1:],
    ),
]


class TestHorseRacingDuals:
    """Tests for horse_racing_duals."""

    @pytest.mark.parametrize("case", argvalues = HORSE_RACING_DUALS_CASES, ids = [case.name for case in HORSE_RACING_DUALS_CASES])
    def test_matches_expected(self, case: HorseRacingDualsCase) -> None:
        assert horse_racing_duals(
            horse_count = case.horse_count,
            strengths = case.strengths,
        ) == case.expected

"""Tests for the CodinGame puzzle Temperatures."""


from dataclasses import dataclass

import pytest
from temperatures import temperatures


@dataclass(frozen = True)
class TemperaturesCase:
    """One line of temperature readings and the one closest to zero."""

    expected: int
    name: str
    reading_count: int
    readings: str


TEMPERATURES_CASES = [
    TemperaturesCase(
        expected = 1,
        name = "Simple test case",
        reading_count = 5,
        readings = "1 -2 -8 4 5",
    ),
    TemperaturesCase(
        expected = -5,
        name = "Only negative numbers",
        reading_count = 3,
        readings = "-12 -5 -137",
    ),
    TemperaturesCase(
        expected = 5,
        name = "Choose the right temperature",
        reading_count = 6,
        readings = "42 -5 12 21 5 24",
    ),
    TemperaturesCase(
        expected = 5,
        name = "Choose the right temperature 2",
        reading_count = 6,
        readings = "42 5 12 21 -5 24",
    ),
    TemperaturesCase(
        expected = 2,
        name = "Complex test case",
        reading_count = 10,
        readings = "-5 -4 -2 12 -40 4 2 18 11 5",
    ),
    TemperaturesCase(
        expected = 0,
        name = "No temperature",
        reading_count = 0,
        readings = "",
    ),
]


class TestTemperatures:
    """Tests for temperatures."""

    @pytest.mark.parametrize("case", argvalues = TEMPERATURES_CASES, ids = [case.name for case in TEMPERATURES_CASES])
    def test_matches_expected(self, case: TemperaturesCase) -> None:
        assert temperatures(
            reading_count = case.reading_count,
            readings = case.readings,
        ) == case.expected

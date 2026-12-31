"""Tests for the CodinGame puzzle Temperatures."""


from dataclasses import dataclass

import pytest
from temperatures import temperatures


@dataclass(frozen=True)
class TemperaturesCase:
    """One line of temperature readings and the one closest to zero."""

    expected: int
    n: int
    name: str
    readings: str


TEMPERATURES_CASES = [
    TemperaturesCase(
        expected=1,
        n=5,
        name="Simple test case",
        readings="1 -2 -8 4 5",
    ),
    TemperaturesCase(
        expected=-5,
        n=3,
        name="Only negative numbers",
        readings="-12 -5 -137",
    ),
    TemperaturesCase(
        expected=5,
        n=6,
        name="Choose the right temperature",
        readings="42 -5 12 21 5 24",
    ),
    TemperaturesCase(
        expected=5,
        n=6,
        name="Choose the right temperature 2",
        readings="42 5 12 21 -5 24",
    ),
    TemperaturesCase(
        expected=2,
        n=10,
        name="Complex test case",
        readings="-5 -4 -2 12 -40 4 2 18 11 5",
    ),
    TemperaturesCase(
        expected=0,
        n=0,
        name="No temperature",
        readings="",
    ),
]


class TestTemperatures:
    """Tests for temperatures."""

    @pytest.mark.parametrize("case", argvalues=TEMPERATURES_CASES, ids=[case.name for case in TEMPERATURES_CASES])
    def test_matches_expected(self, case: TemperaturesCase) -> None:
        assert temperatures(n=case.n, readings=case.readings) == case.expected

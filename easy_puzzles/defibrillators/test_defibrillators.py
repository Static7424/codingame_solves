"""Tests for the CodinGame puzzle Defibrillators."""


from dataclasses import dataclass
from pathlib import Path

import pytest
from defibrillators import defibrillators


@dataclass(frozen = True)
class DefibrillatorsCase:
    """A user's position, some defibrillators and the name of the closest one."""

    defibrillator_lines: list[str]
    expected: str
    latitude: str
    longitude: str
    name: str


COMPLETE_FILE_PATH = Path(__file__).parent / "data" / "complete_file_input.txt"
COMPLETE_FILE = COMPLETE_FILE_PATH.read_text().splitlines()
COMPLETE_FILE_DEFIBRILLATORS = COMPLETE_FILE[3:]
DEFIBRILLATORS_CASES = [
    DefibrillatorsCase(
        defibrillator_lines = [
            "1;Maison de la Prevention Sante;6 rue Maguelone 340000 Montpellier;;3,87952263361082;43,6071285339217",
            "2;Hotel de Ville;1 place Georges Freche 34267 Montpellier;;3,89652239197876;43,5987299452849",
            "3;Zoo de Lunaret;50 avenue Agropolis 34090 Mtp;;3,87388031141133;43,6395872778854",
        ],
        expected = "Maison de la Prevention Sante",
        latitude = "43,608177",
        longitude = "3,879483",
        name = "Example",
    ),
    DefibrillatorsCase(
        defibrillator_lines = COMPLETE_FILE_DEFIBRILLATORS,
        expected = "Cimetiere Saint-Etienne",
        latitude = "43,6260090150577",
        longitude = "3,88995587137398",
        name = "Exact position",
    ),
    DefibrillatorsCase(
        defibrillator_lines = COMPLETE_FILE_DEFIBRILLATORS,
        expected = "Caisse Primaire d'Assurance Maladie",
        latitude = "43,606779",
        longitude = "3,874054",
        name = "Complete file",
    ),
    DefibrillatorsCase(
        defibrillator_lines = COMPLETE_FILE_DEFIBRILLATORS,
        expected = "Amphitheatre d'O",
        latitude = "43,634646",
        longitude = "3,833542",
        name = "Complete file 2",
    ),
]


class TestDefibrillators:
    """Tests for defibrillators."""

    @pytest.mark.parametrize("case", argvalues = DEFIBRILLATORS_CASES, ids = [case.name for case in DEFIBRILLATORS_CASES])
    def test_matches_expected(self, case: DefibrillatorsCase) -> None:
        assert defibrillators(
            defibrillator_lines = case.defibrillator_lines,
            latitude = case.latitude,
            longitude = case.longitude,
        ) == case.expected

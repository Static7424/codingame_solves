"""Tests for the CodinGame puzzle Onboarding."""


from dataclasses import dataclass

import pytest
from onboarding import onboarding


@dataclass(frozen = True)
class OnboardingCase:
    """The turns of one game as (enemy_1, dist_1, enemy_2, dist_2) and the enemy to shoot in each."""

    expected: list[str]
    name: str
    turns: list[tuple[str, int, str, int]]


ONBOARDING_CASES = [
    OnboardingCase(
        expected = [
            "Rock",
            "HotDroid",
            "Bolt",
            "Sectoid",
            "HardHat",
            "Buzz",
            "Zap",
            "Charger",
            "Whacker",
            "MaulMaker",
            "Fuse",
            "NutCracker",
            "Buster",
            "Hitbot",
            "DangerDart",
        ],
        name = "Imminent danger",
        turns = [
            ("Nobody", 9999, "Rock", 70),
            ("Nobody", 9999, "HotDroid", 70),
            ("HardHat", 70, "Bolt", 70),
            ("Sectoid", 56, "HardHat", 60),
            ("Buzz", 59, "HardHat", 50),
            ("Zap", 40, "Buzz", 38),
            ("Zap", 20, "Charger", 34),
            ("Whacker", 36, "Charger", 14),
            ("Whacker", 14, "MaulMaker", 35),
            ("Fuse", 39, "MaulMaker", 16),
            ("Fuse", 19, "NutCracker", 46),
            ("Buster", 32, "NutCracker", 22),
            ("Hitbot", 43, "Buster", 8),
            ("Hitbot", 26, "DangerDart", 40),
            ("Nobody", 9999, "DangerDart", 35),
        ],
    ),
]


class TestOnboarding:
    """Tests for onboarding."""

    @pytest.mark.parametrize("case", argvalues = ONBOARDING_CASES, ids = [case.name for case in ONBOARDING_CASES])
    def test_matches_expected(self, case: OnboardingCase) -> None:
        output = [
            onboarding(
                dist_1 = dist_1,
                dist_2 = dist_2,
                enemy_1 = enemy_1,
                enemy_2 = enemy_2,
            )
            for enemy_1, dist_1, enemy_2, dist_2 in case.turns
        ]
        assert output == case.expected

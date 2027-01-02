"""Tests for the CodinGame puzzle Power of Thor - Episode 1."""


from dataclasses import dataclass

import pytest
from power_of_thor_episode_1 import power_of_thor_episode_1


@dataclass(frozen = True)
class PowerOfThorEpisode1Case:
    """The starting positions of one game and every move Thor makes."""

    expected: list[str]
    initial_thor_x: int
    initial_thor_y: int
    light_x: int
    light_y: int
    name: str


POWER_OF_THOR_EPISODE_1_CASES = [
    PowerOfThorEpisode1Case(
        expected = ["E"] * 26,
        initial_thor_x = 5,
        initial_thor_y = 4,
        light_x = 31,
        light_y = 4,
        name = "Straight line",
    ),
    PowerOfThorEpisode1Case(
        expected = ["N"] * 13,
        initial_thor_x = 31,
        initial_thor_y = 17,
        light_x = 31,
        light_y = 4,
        name = "Up",
    ),
    PowerOfThorEpisode1Case(
        expected = ["SW"] * 13 + ["W"] * 18,
        initial_thor_x = 31,
        initial_thor_y = 4,
        light_x = 0,
        light_y = 17,
        name = "Easy angle",
    ),
    PowerOfThorEpisode1Case(
        expected = ["SE"] * 17 + ["E"] * 19,
        initial_thor_x = 0,
        initial_thor_y = 0,
        light_x = 36,
        light_y = 17,
        name = "Optimal angle",
    ),
]


class TestPowerOfThorEpisode1:
    """Tests for power_of_thor_episode_1."""

    @pytest.mark.parametrize("case", argvalues = POWER_OF_THOR_EPISODE_1_CASES, ids = [case.name for case in POWER_OF_THOR_EPISODE_1_CASES])
    def test_matches_expected(self, case: PowerOfThorEpisode1Case) -> None:
        moves = []
        thor_x = case.initial_thor_x
        thor_y = case.initial_thor_y

        for _ in case.expected:
            move, thor_x, thor_y = power_of_thor_episode_1(
                light_x = case.light_x, light_y = case.light_y, thor_x = thor_x, thor_y = thor_y)
            moves.append(move)

        assert moves == case.expected
        assert (thor_x, thor_y) == (case.light_x, case.light_y)

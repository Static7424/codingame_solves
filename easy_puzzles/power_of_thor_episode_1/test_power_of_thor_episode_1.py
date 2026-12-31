"""Tests for the CodinGame puzzle Power of Thor - Episode 1."""


from dataclasses import dataclass

import pytest
from power_of_thor_episode_1 import power_of_thor_episode_1


@dataclass(frozen=True)
class PowerOfThorEpisode1Case:
    """The starting positions of one game and every move Thor makes."""

    expected: list[str]
    initial_tx: int
    initial_ty: int
    light_x: int
    light_y: int
    name: str


POWER_OF_THOR_EPISODE_1_CASES = [
    PowerOfThorEpisode1Case(
        expected=["E"] * 26,
        initial_tx=5,
        initial_ty=4,
        light_x=31,
        light_y=4,
        name="Straight line",
    ),
    PowerOfThorEpisode1Case(
        expected=["N"] * 13,
        initial_tx=31,
        initial_ty=17,
        light_x=31,
        light_y=4,
        name="Up",
    ),
    PowerOfThorEpisode1Case(
        expected=["SW"] * 13 + ["W"] * 18,
        initial_tx=31,
        initial_ty=4,
        light_x=0,
        light_y=17,
        name="Easy angle",
    ),
    PowerOfThorEpisode1Case(
        expected=["SE"] * 17 + ["E"] * 19,
        initial_tx=0,
        initial_ty=0,
        light_x=36,
        light_y=17,
        name="Optimal angle",
    ),
]


class TestPowerOfThorEpisode1:
    """Tests for power_of_thor_episode_1."""

    @pytest.mark.parametrize("case", argvalues=POWER_OF_THOR_EPISODE_1_CASES, ids=[case.name for case in POWER_OF_THOR_EPISODE_1_CASES])
    def test_matches_expected(self, case: PowerOfThorEpisode1Case) -> None:
        moves = []
        current_tx = case.initial_tx
        current_ty = case.initial_ty

        for _ in case.expected:
            move, current_tx, current_ty = power_of_thor_episode_1(
                current_tx=current_tx, current_ty=current_ty, light_x=case.light_x, light_y=case.light_y)
            moves.append(move)

        assert moves == case.expected
        assert (current_tx, current_ty) == (case.light_x, case.light_y)

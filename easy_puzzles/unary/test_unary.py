"""Tests for the CodinGame puzzle Unary."""

from dataclasses import dataclass

import pytest
from unary import unary


@dataclass(frozen=True)
class UnaryCase:
    """One message and its unary encoding."""

    expected: str
    message: str
    name: str


UNARY_CASES = [
    UnaryCase(
        expected="0 0 00 0000 0 00",
        message="C",
        name="Single character",
    ),
    UnaryCase(
        expected="0 0 00 0000 0 000 00 0000 0 00",
        message="CC",
        name="Repeated character",
    ),
    UnaryCase(
        expected="00 0 0 0 00 00 0 0 00 0 0 0",
        message="%",
        name="Character with a leading zero bit",
    ),
    UnaryCase(
        expected="0 0 00 0000 0 0000 00 0 0 0 00 000 0 000 00 0 0 0 00 0 0 000 00 000 0 0000 00 0 0 0 00 0 0 00 00 0 0 0 00 00000 0 0 00 00 0 000 00 0 0 00 00 0 0 0000000 00 00 0 0 00 0 0 000 00 00 0 0 00 0 0 00 00 0 0 0 00 00 0 0000 00 00 0 00 00 0 0 0 00 00 0 000 00 0 0 0 00 00000 0 00 00 0 0 0 00 0 0 0000 00 00 0 0 00 0 0 00000 00 00 0 000 00 000 0 0 00 0 0 00 00 0 0 000000 00 0000 0 0000 00 00 0 0 00 0 0 00 00 00 0 0 00 000 0 0 00 00000 0 00 00 0 0 0 00 000 0 00 00 0000 0 0000 00 00 0 00 00 0 0 0 00 000000 0 00 00 00 0 0 00 00 0 0 00 00000 0 00 00 0 0 0 00 0 0 0000 00 00 0 0 00 0 0 00000 00 00 0 0000 00 00 0 00 00 0 0 000 00 0 0 0 00 00 0 0 00 000000 0 00 00 00000 0 0 00 00000 0 00 00 0000 0 000 00 0 0 000 00 0 0 00 00 00 0 0 00 000 0 0 00 00000 0 000 00 0 0 00000 00 0 0 0 00 000 0 00 00 0 0 0 00 00 0 0000 00 0 0 0 00 00 0 00 00 00 0 0 00 0 0 0 00 0 0 0 00 00000 0 000 00 00 0 00000 00 0000 0 00 00 0000 0 000 00 000 0 0000 00 00 0 0 00 0 0 0 00 0 0 0 00 0 0 000 00 0",
        message="Chuck Norris' keyboard has 2 keys: 0 and white space.",
        name="Message from Chuck Norris",
    ),
]


class TestUnary:
    """Tests for unary."""

    @pytest.mark.parametrize("case", argvalues=UNARY_CASES, ids=[case.name for case in UNARY_CASES])
    def test_matches_expected(self, case: UnaryCase) -> None:
        assert unary(message=case.message) == case.expected

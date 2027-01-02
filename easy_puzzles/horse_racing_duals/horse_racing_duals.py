"""Solve the CodinGame puzzle Horse-racing Duals."""


def horse_racing_duals(*, horse_count: int, strengths: list[int]) -> int:
    """Find the smallest difference in strength between any two horses."""

    sorted_strengths = sorted(strengths)
    smallest_difference = sorted_strengths[1] - sorted_strengths[0]

    for i in range(horse_count - 1):
        difference = sorted_strengths[i + 1] - sorted_strengths[i]
        smallest_difference = min(smallest_difference, difference)

    return smallest_difference


def main() -> int:
    horse_count = int(input())
    strengths = [int(input()) for _ in range(horse_count)]
    print(horse_racing_duals(horse_count = horse_count, strengths = strengths))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Solve the CodinGame puzzle Temperatures."""


def temperatures(*, n: int, readings: str) -> int:
    """Find the temperature closest to zero, preferring the positive one in a tie."""

    split_readings = readings.split()
    closest_to_zero = 0 if (n == 0) else int(split_readings[0])

    for i in split_readings:
        t = int(i)
        if (abs(t) < abs(closest_to_zero)) or (abs(t) == abs(closest_to_zero) and t > 0 and closest_to_zero < 0):
            closest_to_zero = t

    return closest_to_zero


def main() -> int:
    n = int(input())
    readings = input()
    print(temperatures(n=n, readings=readings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

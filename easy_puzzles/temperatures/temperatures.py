"""Solve the CodinGame puzzle Temperatures."""


def temperatures(*, reading_count: int, readings: str) -> int:
    """Find the temperature closest to zero, preferring the positive one in a tie."""

    split_readings = readings.split()
    closest_to_zero = 0 if (reading_count == 0) else int(split_readings[0])

    for reading in split_readings:
        temperature = int(reading)
        if ((abs(temperature) < abs(closest_to_zero)) or (abs(temperature) == abs(closest_to_zero) and temperature > 0 and closest_to_zero < 0)):
            closest_to_zero = temperature

    return closest_to_zero


def main() -> int:
    reading_count = int(input())
    readings = input()
    print(temperatures(reading_count = reading_count, readings = readings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

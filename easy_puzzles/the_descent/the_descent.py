"""Solve the CodinGame puzzle The Descent."""


def the_descent(*, mountains: list[int]) -> int:
    """Find the index of the highest mountain."""

    highest_mountain_index = 0

    for index, mountain in enumerate(mountains):
        if (mountain > mountains[highest_mountain_index]):
            highest_mountain_index = index

    return highest_mountain_index


def main() -> int:
    # CodinGame stops the program when the game ends
    while (True):
        mountains = [int(input()) for _ in range(8)]
        print(the_descent(mountains = mountains))


if __name__ == "__main__":
    raise SystemExit(main())

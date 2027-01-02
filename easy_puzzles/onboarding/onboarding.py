"""Solve the CodinGame puzzle Onboarding."""


def onboarding(*, dist_1: int, dist_2: int, enemy_1: str, enemy_2: str) -> str:
    """Pick the closest enemy, or the second one when both are equally close."""

    if (dist_1 < dist_2):
        return enemy_1
    else:
        return enemy_2


def main() -> int:
    # CodinGame stops the program when the game ends
    while (True):
        enemy_1 = input()
        dist_1 = int(input())
        enemy_2 = input()
        dist_2 = int(input())
        print(onboarding(
            dist_1 = dist_1,
            dist_2 = dist_2,
            enemy_1 = enemy_1,
            enemy_2 = enemy_2,
        ))


if __name__ == "__main__":
    raise SystemExit(main())

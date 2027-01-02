"""Solve the CodinGame puzzle Power of Thor - Episode 1."""


def power_of_thor_episode_1(*, light_x: int, light_y: int, thor_x: int, thor_y: int) -> tuple[str, int, int]:
    """Pick Thor's next move towards the light and return it with his new position."""

    move_direction = ""

    if (thor_y > light_y and thor_y > 0):
        move_direction = move_direction + "N"
        thor_y = thor_y - 1
    elif (thor_y < light_y and thor_y < 17):
        move_direction = move_direction + "S"
        thor_y = thor_y + 1
    if (thor_x > light_x and thor_x > 0):
        move_direction = move_direction + "W"
        thor_x = thor_x - 1
    elif (thor_x < light_x and thor_x < 39):
        move_direction = move_direction + "E"
        thor_x = thor_x + 1

    return move_direction, thor_x, thor_y


def main() -> int:
    light_x, light_y, thor_x, thor_y = [
        int(coordinate) for coordinate in input().split()]
    # CodinGame stops the program when the game ends
    while (True):
        # Each turn starts with the number of turns left, which the solution does not need
        input()
        move_direction, thor_x, thor_y = power_of_thor_episode_1(
            light_x = light_x, light_y = light_y, thor_x = thor_x, thor_y = thor_y)
        print(move_direction)


if __name__ == "__main__":
    raise SystemExit(main())

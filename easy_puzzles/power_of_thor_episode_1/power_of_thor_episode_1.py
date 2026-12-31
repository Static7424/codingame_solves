"""Solve the CodinGame puzzle Power of Thor - Episode 1."""


def power_of_thor_episode_1(*, current_tx: int, current_ty: int, light_x: int, light_y: int) -> tuple[str, int, int]:
    """Pick Thor's next move towards the light and return it with his new position."""

    move_direction = ""

    if (current_ty > light_y and current_ty > 0):
        move_direction = move_direction + "N"
        current_ty = current_ty - 1
    elif (current_ty < light_y and current_ty < 17):
        move_direction = move_direction + "S"
        current_ty = current_ty + 1
    if (current_tx > light_x and current_tx > 0):
        move_direction = move_direction + "W"
        current_tx = current_tx - 1
    elif (current_tx < light_x and current_tx < 39):
        move_direction = move_direction + "E"
        current_tx = current_tx + 1

    return move_direction, current_tx, current_ty


def main() -> int:
    light_x, light_y, current_tx, current_ty = [int(i) for i in input().split()]
    # CodinGame stops the program when the game ends
    while (True):
        # Each turn starts with the number of turns left, which the solution does not need
        input()
        move_direction, current_tx, current_ty = power_of_thor_episode_1(
            current_tx=current_tx, current_ty=current_ty, light_x=light_x, light_y=light_y)
        print(move_direction)


if __name__ == "__main__":
    raise SystemExit(main())

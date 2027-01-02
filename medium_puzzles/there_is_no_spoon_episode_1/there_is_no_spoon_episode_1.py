"""Solve the CodinGame puzzle There is No Spoon - Episode 1."""


def there_is_no_spoon_episode_1(*, height: int, lines: list[str], width: int) -> list[str]:
    """List each node's coordinates with its nearest right and bottom neighbours, using -1 -1 for a missing one."""

    node_coordinates = []
    results = []

    for lines_index, line in enumerate(lines):
        for line_index, node in enumerate(line):
            if (node == '0'):
                node_coordinates.append([line_index, lines_index])

    for node in node_coordinates:
        result = ""
        for element in node:
            result += f"{element} "
        right_node = [node[0] + 1, node[1]]
        while (right_node not in node_coordinates and right_node[0] < width):
            right_node = [right_node[0] + 1, right_node[1]]

        bottom_node = [node[0], node[1] + 1]
        while (bottom_node not in node_coordinates and bottom_node[1] < height):
            bottom_node = [bottom_node[0], bottom_node[1] + 1]

        if (right_node not in node_coordinates and bottom_node not in node_coordinates):
            result += "-1 -1 -1 -1"
        elif (right_node not in node_coordinates):
            result += "-1 -1 "
            for element in bottom_node:
                result += f"{element} "
            result = result[:-1]
        elif (bottom_node not in node_coordinates):
            for element in right_node:
                result += f"{element} "
            result += "-1 -1"
        else:
            for element in right_node:
                result += f"{element} "
            for element in bottom_node:
                result += f"{element} "
            result = result[:-1]

        results.append(result)

    return results


def main() -> int:
    width = int(input())
    height = int(input())
    lines = [input() for _ in range(height)]
    for line in there_is_no_spoon_episode_1(height = height, lines = lines, width = width):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

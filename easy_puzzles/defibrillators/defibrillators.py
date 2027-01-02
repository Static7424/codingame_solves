"""Solve the CodinGame puzzle Defibrillators."""


import math
from typing import Any


def defibrillators(*, defibrillator_lines: list[str], latitude: str, longitude: str) -> str:

    def _calculate_distance(*, latitude_a: float, latitude_b: float, longitude_a: float, longitude_b: float) -> float:
        """Calculate the distance in kilometres between two points given in radians."""

        x = (longitude_b - longitude_a) * math.cos((latitude_a + latitude_b) / 2)
        y = (latitude_b - latitude_a)
        distance = math.sqrt(x ** 2 + y ** 2) * 6371

        return distance

    def _convert_to_radians(*, decimal_text: str) -> float:
        """Convert a degree value written with a decimal comma to radians."""

        return math.radians(float(decimal_text.replace(",", ".")))

    def _create_defibrillator_dict(*, defibrillator_lines: list[str]) -> dict[str, dict[str, Any]]:
        """Split each line into named fields, keyed by the defibrillator's number."""

        defibrillator_dict = {}

        for defibrillator_line in defibrillator_lines:
            defibrillator_split = defibrillator_line.split(";")
            defibrillator_dict[defibrillator_split[0]] = {
                "name": defibrillator_split[1],
                "address": defibrillator_split[2],
                "contact_phone_number": defibrillator_split[3],
                "longitude": defibrillator_split[4],
                "latitude": defibrillator_split[5]
            }

        return defibrillator_dict

    def _find_min_distance_defibrillator(*, defibrillator_dict: dict[str, dict[str, Any]]) -> dict[str, Any]:
        """Find the defibrillator with the shortest distance."""

        closest_defibrillator_data = {}

        for defibrillator_data in defibrillator_dict.values():
            if ((len(closest_defibrillator_data) < 1) or (defibrillator_data["distance"] < closest_defibrillator_data["distance"])):
                closest_defibrillator_data = defibrillator_data

        return closest_defibrillator_data

    defibrillator_dict = _create_defibrillator_dict(
        defibrillator_lines = defibrillator_lines,
    )

    for defibrillator_data in defibrillator_dict.values():
        defibrillator_data["distance"] = _calculate_distance(
            latitude_a = _convert_to_radians(decimal_text = latitude),
            latitude_b = _convert_to_radians(
                decimal_text = defibrillator_data["latitude"],
            ),
            longitude_a = _convert_to_radians(decimal_text = longitude),
            longitude_b = _convert_to_radians(
                decimal_text = defibrillator_data["longitude"],
            ),
        )

    return _find_min_distance_defibrillator(defibrillator_dict = defibrillator_dict)["name"]


def main() -> int:
    longitude = input()
    latitude = input()
    defibrillator_count = int(input())
    defibrillator_lines = [input() for _ in range(defibrillator_count)]
    print(defibrillators(
        defibrillator_lines = defibrillator_lines,
        latitude = latitude,
        longitude = longitude,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

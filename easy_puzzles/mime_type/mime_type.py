"""Solve the CodinGame puzzle MIME Type."""


def mime_type(*, associations: list[str], file_names: list[str]) -> list[str]:

    def _create_association_dict(*, associations: list[str]) -> dict[str, str]:
        """Match each lowercase file extension to its MIME type."""

        association_dict = {}

        for association in associations:
            extension, mime_type = association.split(" ")
            association_dict[extension.lower()] = mime_type
        return association_dict

    association_dict = _create_association_dict(associations = associations)
    mime_types = []
    unknown_mime_type = "UNKNOWN"

    for file_name in file_names:
        file_extension = file_name.split(".")[-1].lower()
        if ((file_extension not in association_dict) or ("." not in file_name)):
            mime_types.append(unknown_mime_type)
            continue
        mime_types.append(association_dict[file_extension])

    return mime_types


def main() -> int:
    association_count = int(input())
    file_count = int(input())
    associations = [input() for _ in range(association_count)]
    file_names = [input() for _ in range(file_count)]

    for line in mime_type(associations = associations, file_names = file_names):
        print(line)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

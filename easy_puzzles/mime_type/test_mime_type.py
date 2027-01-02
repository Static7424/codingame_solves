"""Tests for the CodinGame puzzle MIME Type."""


from dataclasses import dataclass
from pathlib import Path

import pytest
from mime_type import mime_type


def __read_data(*, file_name: str) -> list[str]:
    """Read every line of a file in the data folder."""

    return (Path(__file__).parent / "data" / file_name).read_text().splitlines()


@dataclass(frozen=True)
class MimeTypeCase:
    """An association table, some file names and the MIME type of each file."""

    associations: list[str]
    expected: list[str]
    file_names: list[str]
    name: str


# The first two lines are the number of associations and the number of file names
LARGE_DATASET = __read_data(file_name="large_dataset_input.txt")
LARGE_DATASET_FILES_START = 2 + int(LARGE_DATASET[0])
MIME_TYPE_CASES = [
    MimeTypeCase(
        associations=["html text/html", "png image/png", "gif image/gif"],
        expected=["image/gif", "image/png", "text/html"],
        file_names=["animated.gif", "portrait.png", "index.html"],
        name="Simple example",
    ),
    MimeTypeCase(
        associations=["txt text/plain", "xml text/xml", "flv video/x-flv"],
        expected=["UNKNOWN", "UNKNOWN", "UNKNOWN", "UNKNOWN"],
        file_names=["image.png", "animated.gif", "script.js", "source.cpp"],
        name="Unknown MIME types",
    ),
    MimeTypeCase(
        associations=["wav audio/x-wav", "mp3 audio/mpeg", "pdf application/pdf"],
        expected=[
            "UNKNOWN",
            "audio/x-wav",
            "UNKNOWN",
            "UNKNOWN",
            "UNKNOWN",
            "application/pdf",
            "UNKNOWN",
            "application/pdf",
            "UNKNOWN",
            "UNKNOWN",
            "UNKNOWN",
        ],
        file_names=[
            "a",
            "a.wav",
            "b.wav.tmp",
            "test.vmp3",
            "pdf",
            ".pdf",
            "mp3",
            "report..pdf",
            "defaultwav",
            ".mp3.",
            "final.",
        ],
        name="Correct division of the extension",
    ),
    MimeTypeCase(
        associations=[
            "png image/png",
            "TIFF image/TIFF",
            "css text/css",
            "TXT text/plain",
        ],
        expected=[
            "text/plain",
            "text/plain",
            "image/TIFF",
            "text/css",
            "image/TIFF",
            "image/png",
            "text/css",
        ],
        file_names=[
            "example.TXT",
            "referecnce.txt",
            "strangename.tiff",
            "resolv.CSS",
            "matrix.TiFF",
            "lanDsCape.Png",
            "extract.cSs",
        ],
        name="Consideration of the case (upper or lower)",
    ),
    MimeTypeCase(
        associations=LARGE_DATASET[2:LARGE_DATASET_FILES_START],
        expected=__read_data(file_name="large_dataset_output.txt"),
        file_names=LARGE_DATASET[LARGE_DATASET_FILES_START:],
        name="Large dataset",
    ),
]


class TestMimeType:
    """Tests for mime_type."""

    @pytest.mark.parametrize("case", argvalues=MIME_TYPE_CASES, ids=[case.name for case in MIME_TYPE_CASES])
    def test_matches_expected(self, case: MimeTypeCase) -> None:
        assert mime_type(
            associations=case.associations,
            file_names=case.file_names,
        ) == case.expected

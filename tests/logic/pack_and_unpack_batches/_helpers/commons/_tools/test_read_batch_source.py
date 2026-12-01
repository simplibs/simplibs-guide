from pathlib import Path

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._tools import read_batch_source


def _write(tmp_path: Path, data: bytes) -> Path:
    file = tmp_path / "f.txt"
    file.write_bytes(data)
    return file


def test_a_text_is_read_as_it_is(tmp_path: Path) -> None:
    assert read_batch_source(_write(tmp_path, b"print(1)\n")) == "print(1)\n"


def test_a_text_without_a_line_end_at_the_end_is_not_given_one(tmp_path: Path) -> None:
    assert read_batch_source(_write(tmp_path, b"print(1)")) == "print(1)"


def test_an_empty_file_is_an_empty_text_and_not_nothing(tmp_path: Path) -> None:
    assert read_batch_source(_write(tmp_path, b"")) == ""


def test_the_letters_with_a_diacritic_are_read_as_utf_8(tmp_path: Path) -> None:
    assert read_batch_source(_write(tmp_path, "žluťoučký kůň\n".encode("utf-8"))) == "žluťoučký kůň\n"


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        pytest.param(b"a\r\nb\r\n", "a\nb\n", id="windows"),
        pytest.param(b"a\nb\n", "a\nb\n", id="unix"),
        pytest.param(b"a\r\nb\nc\r\n", "a\nb\nc\n", id="mixed"),
        pytest.param(b"a\r\n\r\nb", "a\n\nb", id="an-empty-line-in-windows"),
        pytest.param(b"a\rb\n", "a\rb\n", id="a-lone-cr-is-not-a-line-end-and-stays"),
    ],
)
def test_the_line_end_is_always_lf(tmp_path: Path, data: bytes, expected: str) -> None:
    assert read_batch_source(_write(tmp_path, data)) == expected


def test_a_bom_is_part_of_the_text_and_stays(tmp_path: Path) -> None:
    # Dropping it is the business of `strip_python_source`, and only for a bare batch.
    assert read_batch_source(_write(tmp_path, b"\xef\xbb\xbfa\n")) == "\ufeffa\n"


@pytest.mark.parametrize(
    "data",
    [
        pytest.param(b"\x00", id="only-a-zero-byte"),
        pytest.param(b"abc\x00def\n", id="a-zero-byte-in-the-middle"),
        pytest.param(b"abc\n\x00", id="a-zero-byte-at-the-end"),
        pytest.param("a".encode("utf-16"), id="utf-16-has-zero-bytes"),
        pytest.param(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", id="the-start-of-a-png"),
    ],
)
def test_a_file_with_a_zero_byte_is_binary_and_gives_nothing(tmp_path: Path, data: bytes) -> None:
    assert read_batch_source(_write(tmp_path, data)) is None


@pytest.mark.parametrize(
    "data",
    [
        pytest.param(b"\xff\xfe", id="two-bytes-that-are-no-utf-8"),
        pytest.param(b"caf\xe9\n", id="latin-1-text"),
        pytest.param(b"ok\n\xc3\x28\n", id="a-broken-two-byte-sequence"),
    ],
)
def test_a_text_that_is_not_utf_8_gives_nothing(tmp_path: Path, data: bytes) -> None:
    assert read_batch_source(_write(tmp_path, data)) is None


def test_a_folder_cannot_be_read_and_gives_nothing(tmp_path: Path) -> None:
    assert read_batch_source(tmp_path) is None


def test_a_file_that_does_not_exist_gives_nothing(tmp_path: Path) -> None:
    assert read_batch_source(tmp_path / "nowhere.txt") is None


@pytest.mark.revocable_permissions
def test_a_file_without_the_right_to_read_it_gives_nothing(tmp_path: Path) -> None:
    file = _write(tmp_path, b"x\n")
    file.chmod(0o000)

    try:
        result = read_batch_source(file)
    finally:
        file.chmod(0o600)

    assert result is None


def test_the_file_is_not_changed(tmp_path: Path) -> None:
    file = _write(tmp_path, b"a\r\nb\r\n")

    read_batch_source(file)

    assert file.read_bytes() == b"a\r\nb\r\n"

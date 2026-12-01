from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_files import read_batch_text


def test_the_text_of_the_file_is_read_as_utf_8(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes("# >>> a.txt\npříliš\n".encode("utf-8"))

    assert read_batch_text(file) == "# >>> a.txt\npříliš\n"


def test_the_line_ends_of_windows_are_read_as_one_newline(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"# >>> a.txt\r\nx\r\n")

    assert read_batch_text(file) == "# >>> a.txt\nx\n"


def test_an_empty_file_is_an_empty_text(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"")

    assert read_batch_text(file) == ""


def test_a_file_that_does_not_exist_is_a_card_with_its_path(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as caught:
        read_batch_text(tmp_path / "nope.txt")

    assert caught.value.error_name == "GUIDE_BATCH_MISSING_ERROR"
    assert caught.value.value == str(tmp_path / "nope.txt")


def test_a_folder_in_the_place_of_the_file_is_taken_as_a_file_that_does_not_exist(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as caught:
        read_batch_text(tmp_path)

    assert caught.value.error_name == "GUIDE_BATCH_MISSING_ERROR"


def test_a_file_that_is_not_utf_8_is_a_card_that_says_why(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"# >>> a.txt\n\xff\xfe\n")

    with pytest.raises(GuideError) as caught:
        read_batch_text(file)

    assert caught.value.error_name == "GUIDE_BATCH_UNREADABLE_ERROR"
    assert caught.value.value == str(file)
    assert "utf-8" in caught.value.what


@pytest.mark.revocable_permissions
def test_a_file_without_the_right_to_read_it_is_a_card(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_text("# >>> a.txt\nx\n", encoding="utf-8")
    file.chmod(0o000)

    try:
        with pytest.raises(GuideError) as caught:
            read_batch_text(file)
    finally:
        file.chmod(0o600)

    assert caught.value.error_name == "GUIDE_BATCH_UNREADABLE_ERROR"
    assert caught.value.value == str(file)


def test_a_bom_at_the_start_of_the_file_is_dropped(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"\xef\xbb\xbf# >>> a.txt\nx\n")

    assert read_batch_text(file) == "# >>> a.txt\nx\n"


def test_a_file_with_nothing_but_a_bom_is_an_empty_text(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"\xef\xbb\xbf")

    assert read_batch_text(file) == ""


def test_a_bom_and_the_line_ends_of_windows_together(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"\xef\xbb\xbf# >>> a.txt\r\nx\r\n")

    assert read_batch_text(file) == "# >>> a.txt\nx\n"


def test_a_bom_that_is_not_at_the_start_is_text_and_stays(tmp_path: Path) -> None:
    file = tmp_path / "batch.txt"
    file.write_bytes(b"# >>> a.txt\n\xef\xbb\xbfx\n")

    assert read_batch_text(file) == "# >>> a.txt\n\ufeffx\n"

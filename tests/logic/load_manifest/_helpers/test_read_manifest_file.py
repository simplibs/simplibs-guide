from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest._helpers import read_manifest_file


def test_a_valid_file_is_returned_as_the_data_of_the_toml(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_text('[tokens]\nNAME = "the name"\n\n[[template]]\ntarget = "a"\nkind = "empty"\n\n[[template]]\ntarget = "b"\nkind = "empty"\n', encoding="utf-8")

    assert read_manifest_file(path) == {
        "tokens": {"NAME": "the name"},
        "template": [{"target": "a", "kind": "empty"}, {"target": "b", "kind": "empty"}],
    }


def test_an_empty_file_is_valid_toml_and_the_checks_of_the_data_say_what_is_missing(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_bytes(b"")

    assert read_manifest_file(path) == {}


def test_the_content_is_not_checked_here(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_text("anything = 1\n", encoding="utf-8")

    assert read_manifest_file(path) == {"anything": 1}


def test_a_file_in_utf8_is_read_with_its_letters(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_bytes('[tokens]\nNAME = "název"\n'.encode("utf-8"))

    assert read_manifest_file(path) == {"tokens": {"NAME": "název"}}


def test_a_missing_file_is_refused_with_its_own_error(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"

    with pytest.raises(GuideError) as caught:
        read_manifest_file(path)

    assert caught.value.error_name == "GUIDE_MANIFEST_MISSING_ERROR"
    assert caught.value.value == str(path)


def test_a_folder_in_the_place_of_the_file_counts_as_missing(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.mkdir()

    with pytest.raises(GuideError) as caught:
        read_manifest_file(path)

    assert caught.value.error_name == "GUIDE_MANIFEST_MISSING_ERROR"


@pytest.mark.parametrize(
    "content",
    [
        pytest.param(b"a = = 1\n", id="a-line-that-is-not-toml"),
        pytest.param(b"[tokens\nNAME = 1\n", id="an-unclosed-table"),
        pytest.param(b"a = 1\na = 2\n", id="a-key-twice"),
        pytest.param(b'a = "\xff\xfe"\n', id="bytes-that-are-not-utf8"),
    ],
)
def test_a_file_that_is_not_valid_toml_in_utf8_is_unreadable(tmp_path: Path, content: bytes) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_bytes(content)

    with pytest.raises(GuideError) as caught:
        read_manifest_file(path)

    assert caught.value.error_name == "GUIDE_MANIFEST_UNREADABLE_ERROR"
    assert caught.value.value == str(path)


def test_the_reason_of_the_reader_is_in_the_sentence(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_bytes(b"a = = 1\n")

    with pytest.raises(GuideError) as caught:
        read_manifest_file(path)

    assert caught.value.what.startswith("The file MANIFEST.toml cannot be read: ")
    assert "line 1" in caught.value.what


def test_a_file_that_the_system_does_not_open_is_unreadable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_bytes(b"a = 1\n")

    def refuse(self: Path, *args: object, **kwargs: object) -> None:
        raise PermissionError(13, "Permission denied")

    monkeypatch.setattr(Path, "open", refuse)

    with pytest.raises(GuideError) as caught:
        read_manifest_file(path)

    assert caught.value.error_name == "GUIDE_MANIFEST_UNREADABLE_ERROR"
    assert "Permission denied" in caught.value.what


@pytest.mark.revocable_permissions
def test_a_file_without_the_right_to_read_it_is_unreadable(tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"
    path.write_bytes(b"a = 1\n")
    path.chmod(0o000)

    try:
        with pytest.raises(GuideError) as caught:
            read_manifest_file(path)
    finally:
        path.chmod(0o600)

    assert caught.value.error_name == "GUIDE_MANIFEST_UNREADABLE_ERROR"

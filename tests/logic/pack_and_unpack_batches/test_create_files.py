from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches import create_files

BATCH = "# >>> src/a.py\nprint(1)\n\n# >>> docs/n.md\ntext\n"


def _write_batch(path: Path, text: str = BATCH) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def test_the_batch_must_be_named(tmp_path: Path) -> None:
    _write_batch(tmp_path / "_create_files_batch.txt")

    with pytest.raises(TypeError):
        create_files(tmp_path)  # type: ignore[call-arg]


def test_a_named_batch_is_used_wherever_it_lies(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "elsewhere" / "my_batch.txt")

    report = create_files(tmp_path / "lib", batch)

    assert report["files"] == ["src/a.py", "docs/n.md"]
    assert (tmp_path / "lib" / "docs" / "n.md").read_bytes() == b"text\n"


def test_a_batch_that_lies_in_the_folder_is_not_looked_for_by_itself(tmp_path: Path) -> None:
    _write_batch(tmp_path / "_create_files_batch.txt", "# >>> default.txt\nd\n")
    batch = _write_batch(tmp_path / "named.txt", "# >>> named.txt\nn\n")

    report = create_files(tmp_path, batch)

    assert report["files"] == ["named.txt"]
    assert not (tmp_path / "default.txt").exists()


def test_a_relative_batch_is_resolved_where_the_caller_stands(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _write_batch(tmp_path / "b.txt")
    monkeypatch.chdir(tmp_path)

    report = create_files(Path("out"), Path("b.txt"))

    assert report["folder"] == str((tmp_path / "out").resolve())
    assert (tmp_path / "out" / "src" / "a.py").is_file()


def test_a_dot_is_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _write_batch(tmp_path / "b.txt")
    monkeypatch.chdir(tmp_path)

    report = create_files(Path("."), Path("b.txt"))

    assert report["folder"] == str(tmp_path.resolve())
    assert (tmp_path / "docs" / "n.md").is_file()


def test_the_batch_of_windows_with_its_line_ends_gives_the_same_files(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "b.txt", BATCH.replace("\n", "\r\n"))

    create_files(tmp_path, batch)

    assert (tmp_path / "src" / "a.py").read_bytes() == b"print(1)\n"


def test_a_preview_writes_nothing_and_says_what_it_would_write(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "b.txt")

    report = create_files(tmp_path, batch, dry_run=True)

    assert report["written"] is False
    assert report["files"] == ["src/a.py", "docs/n.md"]
    assert not (tmp_path / "src").exists()


def test_the_allowed_roots_are_passed_on_and_nothing_is_written_when_one_fails(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "b.txt")

    with pytest.raises(GuideError) as caught:
        create_files(tmp_path, batch, allowed_roots=("src",))

    assert caught.value.error_name == "GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR"
    assert not (tmp_path / "src").exists()


def test_a_wrong_path_late_in_the_batch_stops_before_the_first_file(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "b.txt", "# >>> good.txt\nx\n# >>> ../bad.txt\ny\n")

    with pytest.raises(GuideError) as caught:
        create_files(tmp_path / "lib", batch)

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert not (tmp_path / "lib").exists()
    assert not (tmp_path / "bad.txt").exists()


def test_a_missing_batch_is_looked_for_where_the_caller_stands_and_not_in_the_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "lib").mkdir()
    monkeypatch.chdir(tmp_path)

    with pytest.raises(GuideError) as caught:
        create_files(tmp_path / "lib", Path("nope.txt"))

    assert caught.value.error_name == "GUIDE_BATCH_MISSING_ERROR"
    assert caught.value.value == str(tmp_path.resolve() / "nope.txt")


def test_a_missing_named_batch_names_its_whole_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    with pytest.raises(GuideError) as caught:
        create_files(tmp_path, Path("nope.txt"))

    assert caught.value.error_name == "GUIDE_BATCH_MISSING_ERROR"
    assert caught.value.value == str(tmp_path.resolve() / "nope.txt")


def test_a_batch_that_is_not_utf_8_is_a_card(tmp_path: Path) -> None:
    batch = tmp_path / "b.txt"
    batch.write_bytes(b"# >>> a.txt\n\xff\xfe\n")

    with pytest.raises(GuideError) as caught:
        create_files(tmp_path, batch)

    assert caught.value.error_name == "GUIDE_BATCH_UNREADABLE_ERROR"


def test_a_batch_without_a_marker_is_a_card(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "b.txt", "nothing to see\n")

    with pytest.raises(GuideError) as caught:
        create_files(tmp_path, batch)

    assert caught.value.error_name == "GUIDE_BATCH_EMPTY_ERROR"


def test_a_batch_saved_with_a_bom_does_not_lose_its_first_file(tmp_path: Path) -> None:
    batch = _write_batch(tmp_path / "b.txt", "\ufeff" + BATCH)

    report = create_files(tmp_path / "lib", batch)

    assert report["files"] == ["src/a.py", "docs/n.md"]
    assert (tmp_path / "lib" / "src" / "a.py").read_bytes() == b"print(1)\n"

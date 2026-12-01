from pathlib import Path

import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_files_match_template import check_files_match_template


def write(root: Path, target: str, content: bytes) -> None:
    path = root / target
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)


def test_a_copy_that_is_identical_gives_nothing(tmp_path: Path) -> None:
    write(tmp_path, ".gitignore", b"a\nb\n")

    assert check_files_match_template(tmp_path, {".gitignore": b"a\nb\n"}, {".gitignore": "copy"}) == []


def test_a_copy_that_differs_is_a_finding_that_names_the_kind(tmp_path: Path) -> None:
    write(tmp_path, ".gitignore", b"changed\n")

    assert check_files_match_template(tmp_path, {".gitignore": b"a\nb\n"}, {".gitignore": "copy"}) == [
        {
            "id": "file-differs:.gitignore",
            "check": "file-differs",
            "path": ".gitignore",
            "message": "the file is not identical to its template (kind `copy`)",
        }
    ]


def test_an_empty_file_that_has_content_is_a_finding_of_the_kind_empty(tmp_path: Path) -> None:
    write(tmp_path, "src/simplibs/demo/py.typed", b"something")

    findings = check_files_match_template(tmp_path, {"src/simplibs/demo/py.typed": b""}, {"src/simplibs/demo/py.typed": "empty"})

    assert [finding["message"] for finding in findings] == ["the file is not identical to its template (kind `empty`)"]


def test_an_empty_file_that_is_empty_gives_nothing(tmp_path: Path) -> None:
    write(tmp_path, "py.typed", b"")

    assert check_files_match_template(tmp_path, {"py.typed": b""}, {"py.typed": "empty"}) == []


def test_the_comparison_is_by_bytes_so_a_line_end_makes_a_difference(tmp_path: Path) -> None:
    write(tmp_path, ".gitattributes", b"a\r\nb\r\n")

    findings = check_files_match_template(tmp_path, {".gitattributes": b"a\nb\n"}, {".gitattributes": "copy"})

    assert [finding["path"] for finding in findings] == [".gitattributes"]


@pytest.mark.parametrize("kind", ["tokens", "fill"])
def test_a_file_that_the_author_fills_in_may_differ(tmp_path: Path, kind: str) -> None:
    write(tmp_path, "README.md", b"my own text")

    assert check_files_match_template(tmp_path, {"README.md": b"the template"}, {"README.md": kind}) == []


def test_a_file_that_is_missing_is_not_reported_here(tmp_path: Path) -> None:
    assert check_files_match_template(tmp_path, {".gitignore": b"a"}, {".gitignore": "copy"}) == []


def test_a_folder_in_the_place_of_a_file_is_not_reported_here(tmp_path: Path) -> None:
    (tmp_path / ".gitignore").mkdir()

    assert check_files_match_template(tmp_path, {".gitignore": b"a"}, {".gitignore": "copy"}) == []


@pytest.mark.parametrize(
    "target",
    [
        "_create_files.py", "_create_files_batch.txt", "_create_files_test.txt", "_create_code_zip.py", "_fix_line_endings.py", "_create_batch.py", "_create_bare_batch.py",
        "library_batch.txt", "library_bare_batch.txt",
        "__DOC__/_tools/_create_files.py", "__DOC__/_tools/_create_files_batch.txt", "__DOC__/_tools/_create_code_zip.py",
        "__DOC__/_tools/_fix_line_endings.py", "__DOC__/_tools/_create_batch.py", "__DOC__/_tools/_create_bare_batch.py",
    ],
)
def test_a_working_file_may_differ_from_its_template(tmp_path: Path, target: str) -> None:
    write(tmp_path, target, b"my version")

    assert check_files_match_template(tmp_path, {target: b"template"}, {target: "copy"}) == []


@pytest.mark.parametrize("target", ["src/_create_files.py", "docs/library_batch.txt", "_create_files_2.txt", "_create_files.py.bak"])
def test_a_file_that_only_looks_like_a_working_file_must_match_its_template(tmp_path: Path, target: str) -> None:
    write(tmp_path, target, b"my version")

    findings = check_files_match_template(tmp_path, {target: b"template"}, {target: "copy"})

    assert [finding["path"] for finding in findings] == [target]


def test_every_file_that_differs_has_its_own_finding_in_the_order_of_the_skeleton(tmp_path: Path) -> None:
    write(tmp_path, "b.txt", b"x")
    write(tmp_path, "a.txt", b"x")
    expected = {"b.txt": b"1", "ok.txt": b"x", "a.txt": b"2"}
    write(tmp_path, "ok.txt", b"x")

    findings = check_files_match_template(tmp_path, expected, {"b.txt": "copy", "ok.txt": "copy", "a.txt": "copy"})

    assert [finding["path"] for finding in findings] == ["b.txt", "a.txt"]


def test_nothing_on_the_disk_is_changed(tmp_path: Path) -> None:
    write(tmp_path, "a.txt", b"mine")

    check_files_match_template(tmp_path, {"a.txt": b"template"}, {"a.txt": "copy"})

    assert (tmp_path / "a.txt").read_bytes() == b"mine"

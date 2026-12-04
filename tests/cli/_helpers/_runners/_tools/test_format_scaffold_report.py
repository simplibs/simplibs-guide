import pytest

from simplibs.guide.cli._helpers._runners._tools import format_scaffold_report
from simplibs.guide.logic.scaffold_library import ScaffoldReport


FULL: ScaffoldReport = {
    "folders": ["docs", "__DOC__/_tools"],
    "created": ["LICENSE", "README.md"],
    "overwritten": ["pyproject.toml"],
    "skipped": [".gitignore"],
}
EMPTY: ScaffoldReport = {"folders": [], "created": [], "overwritten": [], "skipped": []}


def test_a_real_run_has_one_line_per_path_in_the_order_folders_created_overwritten_skipped() -> None:
    assert format_scaffold_report(FULL, dry_run=False) == [
        "  folder made         docs",
        "  folder made         __DOC__/_tools",
        "  created             LICENSE",
        "  created             README.md",
        "  overwritten         pyproject.toml",
        "  skipped (exists)    .gitignore",
        "Done: 2 files created, 1 overwritten, 1 skipped.",
    ]


def test_a_dry_run_says_what_would_happen() -> None:
    assert format_scaffold_report(FULL, dry_run=True) == [
        "  would make folder   docs",
        "  would make folder   __DOC__/_tools",
        "  would create        LICENSE",
        "  would create        README.md",
        "  would overwrite     pyproject.toml",
        "  would skip (exists) .gitignore",
        "Dry run, nothing was written: 2 files would be created, 1 would be overwritten, 1 would be skipped.",
    ]


def test_an_empty_report_has_only_the_counts() -> None:
    assert format_scaffold_report(EMPTY, dry_run=False) == ["Done: 0 files created, 0 overwritten, 0 skipped."]
    assert format_scaffold_report(EMPTY, dry_run=True) == ["Dry run, nothing was written: 0 files would be created, 0 would be overwritten, 0 would be skipped."]


@pytest.mark.parametrize("dry_run", [False, True])
@pytest.mark.parametrize("key", ["folders", "created", "overwritten", "skipped"])
def test_the_paths_start_in_the_same_column_whatever_the_label(key: str, dry_run: bool) -> None:
    report: ScaffoldReport = {**EMPTY, key: ["a/b.txt"]}

    line = format_scaffold_report(report, dry_run=dry_run)[0]

    assert line[:2] == "  "
    assert line[22:] == "a/b.txt"
    assert line[2:22].strip() != ""


def test_the_folders_are_not_in_the_counts() -> None:
    report: ScaffoldReport = {**EMPTY, "folders": ["a", "b", "c"]}

    assert format_scaffold_report(report, dry_run=False)[-1] == "Done: 0 files created, 0 overwritten, 0 skipped."


def test_one_file_is_counted_as_one_file() -> None:
    report: ScaffoldReport = {**EMPTY, "created": ["a"]}

    assert format_scaffold_report(report, dry_run=False)[-1] == "Done: 1 file created, 0 overwritten, 0 skipped."


def test_one_file_is_counted_as_one_file_in_a_preview_too() -> None:
    report: ScaffoldReport = {**EMPTY, "created": ["a"]}

    assert format_scaffold_report(report, dry_run=True)[-1] == "Dry run, nothing was written: 1 file would be created, 0 would be overwritten, 0 would be skipped."


def test_several_files_are_counted_in_the_plural() -> None:
    report: ScaffoldReport = {**EMPTY, "created": ["a", "b"], "overwritten": ["c"]}

    assert format_scaffold_report(report, dry_run=False)[-1] == "Done: 2 files created, 1 overwritten, 0 skipped."


def test_dry_run_is_keyword_only() -> None:
    with pytest.raises(TypeError):
        format_scaffold_report(EMPTY, True)  # type: ignore[misc]


def test_the_report_is_not_changed() -> None:
    report: ScaffoldReport = {"folders": ["a"], "created": ["b"], "overwritten": [], "skipped": ["c"]}

    format_scaffold_report(report, dry_run=False)

    assert report == {"folders": ["a"], "created": ["b"], "overwritten": [], "skipped": ["c"]}

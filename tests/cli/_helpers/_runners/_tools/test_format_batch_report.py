from simplibs.guide.cli._helpers._runners._tools import format_batch_report
from simplibs.guide.logic.pack_and_unpack_batches import BatchReport


def _report(files: list[str], overwritten: list[str] | None = None, *, written: bool = True) -> BatchReport:
    return {"folder": "/f", "files": files, "overwritten": overwritten or [], "written": written}


def test_a_real_run_says_what_was_created_and_what_was_overwritten_in_the_order_of_the_batch() -> None:
    report = _report(["src/a.py", "docs/n.md", "src/b.py"], ["docs/n.md"])

    assert format_batch_report(report, dry_run=False) == [
        "Created: src/a.py",
        "Overwritten: docs/n.md",
        "Created: src/b.py",
        "",
        "Finished: 3 files processed.",
    ]


def test_a_preview_says_what_would_be_created_and_what_would_be_overwritten() -> None:
    report = _report(["src/a.py", "docs/n.md"], ["src/a.py"], written=False)

    assert format_batch_report(report, dry_run=True) == [
        "Would overwrite: src/a.py",
        "Would create: docs/n.md",
        "",
        "Dry run, nothing written: 2 files planned.",
    ]


def test_a_batch_of_one_file_is_counted_as_one_file() -> None:
    assert format_batch_report(_report(["a.txt"]), dry_run=False)[-1] == "Finished: 1 file processed."
    assert format_batch_report(_report(["a.txt"], written=False), dry_run=True)[-1] == "Dry run, nothing written: 1 file planned."


def test_no_file_is_only_the_closing_line() -> None:
    assert format_batch_report(_report([]), dry_run=False) == ["", "Finished: 0 files processed."]
    assert format_batch_report(_report([], written=False), dry_run=True) == ["", "Dry run, nothing written: 0 files planned."]


def test_a_path_is_shown_as_it_is_with_its_spaces() -> None:
    assert format_batch_report(_report(["a b/c d.txt"]), dry_run=False)[0] == "Created: a b/c d.txt"


def test_every_file_is_named_once() -> None:
    report = _report(["a.txt", "b.txt"], ["a.txt", "b.txt"])

    lines = format_batch_report(report, dry_run=False)

    assert [line for line in lines if line.startswith("Overwritten: ")] == ["Overwritten: a.txt", "Overwritten: b.txt"]
    assert not any(line.startswith("Created: ") for line in lines)

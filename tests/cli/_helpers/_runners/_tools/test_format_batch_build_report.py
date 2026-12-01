import pytest

from simplibs.guide.cli._helpers._runners._tools import format_batch_build_report
from simplibs.guide.logic.pack_and_unpack_batches import BatchBuildReport


def _report(
    files: list[str],
    skipped: dict[str, str] | None = None,
    *,
    output: str = "/o/lib_batch.txt",
    written: bool = True,
    size_kb: int = 3,
) -> BatchBuildReport:
    return {"folder": "/f", "output": output, "files": files, "skipped": skipped or {}, "written": written, "size_kb": size_kb}


# ---------------------------------------------------------------- a real run


def test_a_real_run_is_one_line_with_the_count_the_size_and_the_batch() -> None:
    report = _report(["a.txt", "b.txt", "sub/c.txt"])

    assert format_batch_build_report(report, dry_run=False) == ["Packed 3 files (3 KB) into /o/lib_batch.txt"]


def test_a_real_run_does_not_list_the_packed_paths() -> None:
    lines = format_batch_build_report(_report(["a.txt", "b.txt"]), dry_run=False)

    assert not any(line.startswith(("a.txt", "b.txt")) for line in lines)


def test_one_file_is_one_file_and_not_one_files() -> None:
    assert format_batch_build_report(_report(["a.txt"]), dry_run=False) == ["Packed 1 file (3 KB) into /o/lib_batch.txt"]


def test_the_size_is_the_size_of_the_report() -> None:
    assert format_batch_build_report(_report(["a.txt"], size_kb=1234), dry_run=False) == ["Packed 1 file (1234 KB) into /o/lib_batch.txt"]


def test_a_real_run_names_the_batch_of_the_report() -> None:
    lines = format_batch_build_report(_report(["a.txt"], output="/work/my lib/x_bare_batch.txt"), dry_run=False)

    assert lines == ["Packed 1 file (3 KB) into /work/my lib/x_bare_batch.txt"]


def test_the_files_that_were_left_out_come_first_one_line_each_and_the_count_closes_the_line() -> None:
    report = _report(["a.txt"], {"bin.dat": "not UTF-8 text", "sub/m.txt": "has a marker"})

    assert format_batch_build_report(report, dry_run=False) == [
        "Left out: bin.dat (not UTF-8 text)",
        "Left out: sub/m.txt (has a marker)",
        "Packed 1 file (3 KB) into /o/lib_batch.txt, 2 left out",
    ]


def test_the_files_that_were_left_out_keep_the_order_of_the_report() -> None:
    report = _report(["a.txt"], {"z.dat": "r1", "a.dat": "r2", "m.dat": "r3"})

    lines = format_batch_build_report(report, dry_run=False)

    assert lines[:3] == ["Left out: z.dat (r1)", "Left out: a.dat (r2)", "Left out: m.dat (r3)"]


def test_the_reason_is_written_as_it_is_with_its_backticks() -> None:
    report = _report(["a.txt"], {"m.txt": "has a line that starts with `# >>> `"})

    assert format_batch_build_report(report, dry_run=False)[0] == "Left out: m.txt (has a line that starts with `# >>> `)"


def test_one_file_left_out_is_counted_in_the_closing_line() -> None:
    lines = format_batch_build_report(_report(["a.txt", "b.txt"], {"bin.dat": "not UTF-8 text"}), dry_run=False)

    assert lines[-1] == "Packed 2 files (3 KB) into /o/lib_batch.txt, 1 left out"


def test_no_file_left_out_adds_nothing_to_the_closing_line() -> None:
    assert "left out" not in format_batch_build_report(_report(["a.txt"]), dry_run=False)[-1]


# ---------------------------------------------------------------- a preview


def test_a_preview_lists_the_paths_then_an_empty_line_and_says_what_would_be_done() -> None:
    report = _report(["a.txt", "sub/b.txt"], written=False, size_kb=0)

    assert format_batch_build_report(report, dry_run=True) == [
        "a.txt",
        "sub/b.txt",
        "",
        "Dry run: 2 files would be packed into /o/lib_batch.txt",
    ]


def test_a_preview_of_one_file_says_one_file() -> None:
    report = _report(["a.txt"], written=False, size_kb=0)

    assert format_batch_build_report(report, dry_run=True) == ["a.txt", "", "Dry run: 1 file would be packed into /o/lib_batch.txt"]


def test_a_preview_with_no_file_is_only_the_closing_part() -> None:
    report = _report([], written=False, size_kb=0)

    assert format_batch_build_report(report, dry_run=True) == ["", "Dry run: 0 files would be packed into /o/lib_batch.txt"]


def test_a_preview_lists_the_paths_first_then_the_files_that_would_be_left_out() -> None:
    report = _report(["a.txt"], {"bin.dat": "not UTF-8 text"}, written=False, size_kb=0)

    assert format_batch_build_report(report, dry_run=True) == [
        "a.txt",
        "Left out: bin.dat (not UTF-8 text)",
        "",
        "Dry run: 1 file would be packed into /o/lib_batch.txt, 1 left out",
    ]


def test_a_preview_says_nothing_about_the_size() -> None:
    lines = format_batch_build_report(_report(["a.txt"], written=False, size_kb=77), dry_run=True)

    assert not any("KB" in line for line in lines)


# ---------------------------------------------------------------- the shape of the function


def test_the_lines_are_a_list_of_text_without_line_ends() -> None:
    lines = format_batch_build_report(_report(["a.txt"], {"b.dat": "r"}), dry_run=False)

    assert isinstance(lines, list)
    assert all(isinstance(line, str) and "\n" not in line for line in lines)


def test_the_report_is_not_changed() -> None:
    report = _report(["a.txt", "b.txt"], {"bin.dat": "not UTF-8 text"})
    before = {"files": list(report["files"]), "skipped": dict(report["skipped"]), "output": report["output"]}

    format_batch_build_report(report, dry_run=False)
    format_batch_build_report(report, dry_run=True)

    assert {"files": report["files"], "skipped": report["skipped"], "output": report["output"]} == before


def test_the_dry_run_must_be_named() -> None:
    with pytest.raises(TypeError):
        format_batch_build_report(_report(["a.txt"]), True)  # type: ignore[misc]

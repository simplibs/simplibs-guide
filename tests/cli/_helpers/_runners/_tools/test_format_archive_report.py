from simplibs.guide.cli._helpers._runners._tools import format_archive_report


def test_a_preview_lists_the_paths_and_says_where_the_zip_would_be_written() -> None:
    report = {"folder": "/f", "output": "/x/out.zip", "files": ["a.txt", "sub/b.txt"], "written": False, "size_kb": 0}

    assert format_archive_report(report, dry_run=True) == [
        "a.txt",
        "sub/b.txt",
        "",
        "Dry run: 2 files would be packed into /x/out.zip",
    ]


def test_a_preview_of_nothing_is_only_the_closing_line() -> None:
    report = {"folder": "/f", "output": "/x/out.zip", "files": [], "written": False, "size_kb": 0}

    assert format_archive_report(report, dry_run=True) == ["", "Dry run: 0 files would be packed into /x/out.zip"]


def test_a_real_run_is_one_line_with_the_count_the_size_and_the_zip() -> None:
    report = {"folder": "/f", "output": "/x/out.zip", "files": ["a.txt", "sub/b.txt"], "written": True, "size_kb": 3}

    assert format_archive_report(report, dry_run=False) == ["Packed 2 files (3 KB) into /x/out.zip"]


def test_one_file_is_one_file_in_a_preview() -> None:
    report = {"folder": "/f", "output": "/x/out.zip", "files": ["a.txt"], "written": False, "size_kb": 0}

    assert format_archive_report(report, dry_run=True) == ["a.txt", "", "Dry run: 1 file would be packed into /x/out.zip"]


def test_one_file_is_one_file_in_a_real_run() -> None:
    report = {"folder": "/f", "output": "/x/out.zip", "files": ["a.txt"], "written": True, "size_kb": 1}

    assert format_archive_report(report, dry_run=False) == ["Packed 1 file (1 KB) into /x/out.zip"]

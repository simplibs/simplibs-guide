from simplibs.guide.logic.archive_library import ArchiveReport


def test_the_report_has_exactly_these_keys_and_types() -> None:
    assert ArchiveReport.__annotations__ == {
        "folder": str,
        "output": str,
        "files": list[str],
        "written": bool,
        "size_kb": int,
    }


def test_every_key_of_the_report_is_required() -> None:
    assert ArchiveReport.__required_keys__ == frozenset({"folder", "output", "files", "written", "size_kb"})

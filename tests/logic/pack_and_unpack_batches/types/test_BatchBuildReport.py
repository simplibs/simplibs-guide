from simplibs.guide.logic.pack_and_unpack_batches import BatchBuildReport


def test_the_report_has_exactly_these_keys_and_types() -> None:
    assert BatchBuildReport.__annotations__ == {
        "folder": str,
        "output": str,
        "files": list[str],
        "skipped": dict[str, str],
        "written": bool,
        "size_kb": int,
    }


def test_every_key_of_the_report_is_required() -> None:
    assert BatchBuildReport.__required_keys__ == frozenset({"folder", "output", "files", "skipped", "written", "size_kb"})

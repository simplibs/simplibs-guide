from simplibs.guide.logic.pack_and_unpack_batches import BatchReport


def test_the_report_has_exactly_these_keys_and_types() -> None:
    assert BatchReport.__annotations__ == {
        "folder": str,
        "files": list[str],
        "overwritten": list[str],
        "written": bool,
    }


def test_every_key_of_the_report_is_required() -> None:
    assert BatchReport.__required_keys__ == frozenset({"folder", "files", "overwritten", "written"})

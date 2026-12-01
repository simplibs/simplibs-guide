from simplibs.guide.logic.scaffold_library import ScaffoldReport


def test_the_report_has_exactly_four_keys_with_their_types() -> None:
    assert ScaffoldReport.__annotations__ == {
        "folders": list[str],
        "created": list[str],
        "overwritten": list[str],
        "skipped": list[str],
    }


def test_every_key_is_required() -> None:
    assert ScaffoldReport.__required_keys__ == frozenset({"folders", "created", "overwritten", "skipped"})
    assert ScaffoldReport.__optional_keys__ == frozenset()


def test_at_run_time_a_report_is_a_plain_dict() -> None:
    report = ScaffoldReport(folders=[], created=["a"], overwritten=[], skipped=[])

    assert type(report) is dict
    assert report == {"folders": [], "created": ["a"], "overwritten": [], "skipped": []}

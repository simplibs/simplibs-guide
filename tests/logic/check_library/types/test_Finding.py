from simplibs.guide.logic.check_library import Finding


def test_the_finding_has_exactly_four_keys_of_the_type_text() -> None:
    assert Finding.__annotations__ == {"id": str, "check": str, "path": str, "message": str}


def test_every_key_is_required() -> None:
    assert Finding.__required_keys__ == frozenset({"id", "check", "path", "message"})
    assert Finding.__optional_keys__ == frozenset()


def test_at_run_time_a_finding_is_a_plain_dict() -> None:
    finding = Finding(id="a:b", check="a", path="b", message="m")

    assert type(finding) is dict
    assert finding == {"id": "a:b", "check": "a", "path": "b", "message": "m"}

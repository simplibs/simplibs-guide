from simplibs.guide.logic.check_library._helpers.ignore_rules._types import IgnoreRule


def test_the_rule_has_a_path_a_reason_and_the_names_of_checks() -> None:
    assert set(IgnoreRule.__annotations__) == {"path", "reason", "checks"}
    assert IgnoreRule.__annotations__["path"] is str
    assert IgnoreRule.__annotations__["reason"] is str


def test_the_path_and_the_reason_are_required_and_the_checks_are_not() -> None:
    assert IgnoreRule.__required_keys__ == frozenset({"path", "reason"})
    assert IgnoreRule.__optional_keys__ == frozenset({"checks"})


def test_at_run_time_a_rule_is_a_plain_dict() -> None:
    rule = IgnoreRule(path="docs/**", reason="the guides name the tokens")

    assert type(rule) is dict
    assert rule == {"path": "docs/**", "reason": "the guides name the tokens"}


def test_a_rule_may_name_checks() -> None:
    rule = IgnoreRule(path="docs/**", reason="r", checks=["link-broken"])

    assert rule["checks"] == ["link-broken"]

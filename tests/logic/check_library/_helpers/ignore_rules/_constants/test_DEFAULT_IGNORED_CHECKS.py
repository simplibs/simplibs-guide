from simplibs.guide.logic.check_library._helpers.ignore_rules._constants import DEFAULT_IGNORED_CHECKS


def test_a_rule_without_checks_means_the_four_searches_for_something_left() -> None:
    assert DEFAULT_IGNORED_CHECKS == ("token-left", "todo-left", "comment-left", "placeholder-left")


def test_the_names_cannot_be_changed() -> None:
    assert type(DEFAULT_IGNORED_CHECKS) is tuple


def test_the_check_of_the_links_is_not_one_of_them() -> None:
    assert "link-broken" not in DEFAULT_IGNORED_CHECKS

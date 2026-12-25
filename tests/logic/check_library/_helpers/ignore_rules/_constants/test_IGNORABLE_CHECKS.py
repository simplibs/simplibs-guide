from simplibs.guide.logic.check_library._helpers.ignore_rules._constants import DEFAULT_IGNORED_CHECKS, IGNORABLE_CHECKS


def test_the_checks_that_a_rule_may_name() -> None:
    assert IGNORABLE_CHECKS == ("token-left", "todo-left", "comment-left", "placeholder-left", "link-broken", "typing-differs", "coverage-differs", "keyword-missing", "legend-missing", "dependency-differs")


def test_the_names_cannot_be_changed() -> None:
    assert type(IGNORABLE_CHECKS) is tuple


def test_every_check_that_a_rule_leaves_out_by_default_may_also_be_named() -> None:
    assert set(DEFAULT_IGNORED_CHECKS) <= set(IGNORABLE_CHECKS)


def test_the_checks_of_the_skeleton_and_of_the_facts_cannot_be_left_out() -> None:
    assert not {"missing-file", "file-differs", "namespace-init", "version-differs", "python-differs", "license-year-differs", "ignore-unused"} & set(IGNORABLE_CHECKS)

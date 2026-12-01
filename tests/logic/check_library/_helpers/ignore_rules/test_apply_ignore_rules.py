from simplibs.guide.logic.check_library._helpers.ignore_rules import apply_ignore_rules


TEXTS = {"README.md": "r", "docs/a.md": "a", "docs/x/b.md": "b", "tests/t.py": "t"}


def test_without_rules_every_file_stays() -> None:
    assert apply_ignore_rules(TEXTS, [], "todo-left") == TEXTS


def test_the_files_of_a_rule_are_left_out_and_the_others_stay_in_their_order() -> None:
    kept = apply_ignore_rules(TEXTS, [{"path": "docs/**", "reason": "r"}], "todo-left")

    assert list(kept) == ["README.md", "tests/t.py"]
    assert kept == {"README.md": "r", "tests/t.py": "t"}


def test_a_file_that_two_rules_match_is_left_out_once() -> None:
    rules = [{"path": "docs/**", "reason": "r"}, {"path": "**/*.md", "reason": "r"}]

    assert list(apply_ignore_rules(TEXTS, rules, "todo-left")) == ["tests/t.py"]


def test_a_rule_without_checks_leaves_its_files_out_of_the_four_searches_for_something_left() -> None:
    rules = [{"path": "docs/**", "reason": "r"}]

    for check in ("token-left", "todo-left", "comment-left", "placeholder-left"):
        assert "docs/a.md" not in apply_ignore_rules(TEXTS, rules, check)


def test_a_rule_without_checks_does_not_touch_the_check_of_the_links() -> None:
    rules = [{"path": "docs/**", "reason": "r"}]

    assert apply_ignore_rules(TEXTS, rules, "link-broken") == TEXTS


def test_a_rule_that_names_a_check_leaves_its_files_out_of_that_check_only() -> None:
    rules = [{"path": "docs/**", "reason": "r", "checks": ["link-broken"]}]

    assert list(apply_ignore_rules(TEXTS, rules, "link-broken")) == ["README.md", "tests/t.py"]
    assert apply_ignore_rules(TEXTS, rules, "todo-left") == TEXTS


def test_a_rule_that_names_two_checks_counts_for_both() -> None:
    rules = [{"path": "docs/**", "reason": "r", "checks": ["todo-left", "link-broken"]}]

    assert "docs/a.md" not in apply_ignore_rules(TEXTS, rules, "todo-left")
    assert "docs/a.md" not in apply_ignore_rules(TEXTS, rules, "link-broken")
    assert "docs/a.md" in apply_ignore_rules(TEXTS, rules, "token-left")


def test_a_rule_that_matches_no_file_changes_nothing() -> None:
    assert apply_ignore_rules(TEXTS, [{"path": "nope/**", "reason": "r"}], "todo-left") == TEXTS


def test_no_files_give_no_files() -> None:
    assert apply_ignore_rules({}, [{"path": "docs/**", "reason": "r"}], "todo-left") == {}


def test_the_texts_that_were_given_are_not_changed() -> None:
    texts = dict(TEXTS)

    apply_ignore_rules(texts, [{"path": "docs/**", "reason": "r"}], "todo-left")

    assert texts == TEXTS

from simplibs.guide.logic.check_library._helpers.ignore_rules import find_unused_ignore_rules


TEXTS = {"README.md": "r", "docs/a.md": "a", "docs/x/b.md": "b", "tests/t.py": "t"}


def test_without_rules_nothing_is_reported() -> None:
    assert find_unused_ignore_rules(TEXTS, []) == []


def test_a_rule_that_matches_a_file_is_used() -> None:
    assert find_unused_ignore_rules(TEXTS, [{"path": "docs/**", "reason": "r"}]) == []


def test_a_rule_that_matches_no_file_is_a_finding_with_its_own_id() -> None:
    assert find_unused_ignore_rules(TEXTS, [{"path": "nope/**", "reason": "r"}]) == [
        {
            "id": "ignore-unused:pyproject.toml#nope/**",
            "check": "ignore-unused",
            "path": "pyproject.toml#nope/**",
            "message": "the rule 'nope/**' of `[tool.simplibs-guide.check]` matches no file; delete it",
        }
    ]


def test_two_unused_rules_have_two_ids_in_the_order_of_the_rules() -> None:
    rules = [{"path": "b/**", "reason": "r"}, {"path": "docs/**", "reason": "r"}, {"path": "a/**", "reason": "r"}]

    assert [finding["id"] for finding in find_unused_ignore_rules(TEXTS, rules)] == ["ignore-unused:pyproject.toml#b/**", "ignore-unused:pyproject.toml#a/**"]


def test_a_rule_that_names_a_check_is_used_when_it_matches_any_file_whatever_the_check() -> None:
    assert find_unused_ignore_rules(TEXTS, [{"path": "docs/**", "reason": "r", "checks": ["link-broken"]}]) == []


def test_no_files_leave_every_rule_unused() -> None:
    assert len(find_unused_ignore_rules({}, [{"path": "docs/**", "reason": "r"}])) == 1


def test_the_texts_that_were_given_are_not_changed() -> None:
    texts = dict(TEXTS)

    find_unused_ignore_rules(texts, [{"path": "docs/**", "reason": "r"}])

    assert texts == TEXTS

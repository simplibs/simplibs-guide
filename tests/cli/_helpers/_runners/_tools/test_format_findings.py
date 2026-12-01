from simplibs.guide.cli._helpers._runners._tools import format_findings
from simplibs.guide.logic.check_library import Finding


def finding(identifier: str, message: str) -> Finding:
    check, _, path = identifier.partition(":")
    return {"id": identifier, "check": check, "path": path, "message": message}


def test_nothing_found_is_one_short_sentence() -> None:
    assert format_findings([]) == ["No problems found."]


def test_one_finding_has_the_count_in_the_singular_and_two_lines() -> None:
    assert format_findings([finding("todo-left:README.md", "1 x `TODO(simplibs)`, the first on line 3: 'x'")]) == [
        "Found 1 problem:",
        "  todo-left:README.md",
        "      1 x `TODO(simplibs)`, the first on line 3: 'x'",
    ]


def test_more_findings_have_the_count_in_the_plural_and_two_lines_each_in_their_order() -> None:
    findings = [finding("a:one", "first"), finding("b:two", "second"), finding("c:three", "third")]

    assert format_findings(findings) == [
        "Found 3 problems:",
        "  a:one",
        "      first",
        "  b:two",
        "      second",
        "  c:three",
        "      third",
    ]


def test_two_findings_are_already_the_plural() -> None:
    assert format_findings([finding("a:one", "first"), finding("b:two", "second")])[0] == "Found 2 problems:"


def test_only_the_id_and_the_message_are_written() -> None:
    lines = format_findings([{"id": "x:y", "check": "CHECK", "path": "PATH", "message": "m"}])

    assert "CHECK" not in "\n".join(lines)
    assert "PATH" not in "\n".join(lines)


def test_the_findings_are_not_changed() -> None:
    findings = [finding("a:one", "first")]

    format_findings(findings)

    assert findings == [finding("a:one", "first")]

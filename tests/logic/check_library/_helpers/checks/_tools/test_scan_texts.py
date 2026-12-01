import re

import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import TODO_PATTERN
from simplibs.guide.logic.check_library._helpers.checks._tools import scan_texts


TODO = TODO_PATTERN


def test_a_file_that_holds_the_pattern_gives_one_finding_with_the_line_and_the_text() -> None:
    findings = scan_texts({"a.md": "# Title\nTODO(simplibs) write it\n"}, TODO, "todo-left", "TODO(simplibs)")

    assert findings == [
        {
            "id": "todo-left:a.md",
            "check": "todo-left",
            "path": "a.md",
            "message": "1 x TODO(simplibs), the first on line 2: 'TODO(simplibs) write it'",
        }
    ]


def test_a_file_that_does_not_hold_the_pattern_gives_nothing() -> None:
    assert scan_texts({"a.md": "all done\n"}, TODO, "todo-left", "TODO(simplibs)") == []


def test_no_files_give_no_findings() -> None:
    assert scan_texts({}, TODO, "todo-left", "TODO(simplibs)") == []


def test_an_empty_file_gives_nothing() -> None:
    assert scan_texts({"a.md": ""}, TODO, "todo-left", "TODO(simplibs)") == []


def test_the_matches_in_one_file_are_counted_and_only_the_first_is_shown() -> None:
    text = "TODO(simplibs) one\nx\nTODO(simplibs) two TODO(simplibs) three\n"

    message = scan_texts({"a.md": text}, TODO, "c", "w")[0]["message"]

    assert message == "3 x w, the first on line 1: 'TODO(simplibs) one'"


def test_every_file_with_a_match_has_its_own_finding_in_the_order_of_the_files() -> None:
    texts = {"b.md": "TODO(simplibs)", "a.md": "clean", "c.md": "TODO(simplibs)"}

    assert [finding["path"] for finding in scan_texts(texts, TODO, "c", "w")] == ["b.md", "c.md"]


@pytest.mark.parametrize(
    ("text", "line"),
    [
        pytest.param("TODO(simplibs)", 1, id="the-first-line"),
        pytest.param("\n\nTODO(simplibs)", 3, id="after-blank-lines"),
        pytest.param("a\nb\nc\nTODO(simplibs)\nd", 4, id="in-the-middle"),
        pytest.param("a\r\nb\r\nTODO(simplibs)\r\n", 3, id="with-windows-line-ends"),
        pytest.param("a\nTODO(simplibs)", 2, id="the-last-line-has-no-line-end"),
    ],
)
def test_the_line_is_counted_from_one(text: str, line: int) -> None:
    message = scan_texts({"a.md": text}, TODO, "c", "w")[0]["message"]

    assert f"the first on line {line}:" in message


@pytest.mark.parametrize(
    ("text", "line", "shown"),
    [
        pytest.param("first\x0csecond line\nTODO(simplibs) here\n", 2, "TODO(simplibs) here", id="a-form-feed-before-it"),
        pytest.param("aaa\rbbb\rTODO(simplibs)\n", 1, "aaa\rbbb\rTODO(simplibs)", id="a-lone-carriage-return-is-no-line-end"),
        pytest.param("a\u2028b\nTODO(simplibs)", 2, "TODO(simplibs)", id="a-unicode-line-separator-before-it"),
        pytest.param("a\x85b\nTODO(simplibs)", 2, "TODO(simplibs)", id="a-next-line-character-before-it"),
        pytest.param("a\x0bb\nTODO(simplibs)", 2, "TODO(simplibs)", id="a-vertical-tab-before-it"),
    ],
)
def test_only_the_newline_character_ends_a_line_so_the_shown_line_is_the_counted_one(text: str, line: int, shown: str) -> None:
    message = scan_texts({"a.md": text}, TODO, "c", "w")[0]["message"]

    assert message == f"1 x w, the first on line {line}: {shown!r}"


def test_the_carriage_return_of_a_windows_line_end_is_not_shown() -> None:
    message = scan_texts({"a.md": "a\r\n  TODO(simplibs) x  \r\nb"}, TODO, "c", "w")[0]["message"]

    assert message == "1 x w, the first on line 2: 'TODO(simplibs) x'"


def test_the_shown_line_is_stripped_and_cut_to_sixty_characters() -> None:
    long_line = "TODO(simplibs) " + "x" * 80

    message = scan_texts({"a.md": f"   {long_line}   \n"}, TODO, "c", "w")[0]["message"]

    assert message == f"1 x w, the first on line 1: {long_line[:60]!r}"
    assert len(long_line[:60]) == 60


def test_a_line_of_exactly_sixty_characters_is_shown_whole() -> None:
    line = "TODO(simplibs) " + "y" * 45

    assert len(line) == 60
    assert scan_texts({"a.md": line}, TODO, "c", "w")[0]["message"] == f"1 x w, the first on line 1: {line!r}"


def test_the_line_is_shown_as_repr_so_quotes_and_tabs_are_visible() -> None:
    message = scan_texts({"a.md": "it's\tTODO(simplibs)"}, TODO, "c", "w")[0]["message"]

    assert message == "1 x w, the first on line 1: \"it's\\tTODO(simplibs)\""


def test_a_match_that_runs_over_two_lines_is_put_on_the_line_where_it_starts() -> None:
    pattern = re.compile(r"start\nend")

    message = scan_texts({"a.md": "x\nstart\nend\ny"}, pattern, "c", "w")[0]["message"]

    assert "the first on line 2:" in message


def test_the_pattern_may_use_flags_of_its_own() -> None:
    pattern = re.compile(r"^x", re.MULTILINE)

    message = scan_texts({"a.md": "a\nx\nb\nx"}, pattern, "c", "w")[0]["message"]

    assert message == "2 x w, the first on line 2: 'x'"


@pytest.mark.parametrize("paths", [["b.md"], ("b.md",), {"b.md"}, frozenset({"b.md"})])
def test_only_the_files_that_are_named_are_searched(paths: object) -> None:
    texts = {"a.md": "TODO(simplibs)", "b.md": "TODO(simplibs)"}

    findings = scan_texts(texts, TODO, "c", "w", paths=paths)  # type: ignore[arg-type]

    assert [finding["path"] for finding in findings] == ["b.md"]


def test_without_paths_every_file_is_searched() -> None:
    texts = {"a.md": "TODO(simplibs)", "b.md": "TODO(simplibs)"}

    assert [finding["path"] for finding in scan_texts(texts, TODO, "c", "w", paths=None)] == ["a.md", "b.md"]


def test_an_empty_list_of_paths_searches_nothing() -> None:
    assert scan_texts({"a.md": "TODO(simplibs)"}, TODO, "c", "w", paths=[]) == []


def test_a_name_that_is_not_among_the_texts_is_ignored() -> None:
    assert scan_texts({"a.md": "clean"}, TODO, "c", "w", paths=["missing.md"]) == []


def test_the_paths_are_keyword_only() -> None:
    with pytest.raises(TypeError):
        scan_texts({"a.md": "x"}, TODO, "c", "w", ["a.md"])  # type: ignore[misc]


def test_the_texts_are_not_changed() -> None:
    texts = {"a.md": "TODO(simplibs)\r\n"}

    scan_texts(texts, TODO, "c", "w")

    assert texts == {"a.md": "TODO(simplibs)\r\n"}

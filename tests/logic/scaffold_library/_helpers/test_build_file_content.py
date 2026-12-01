from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library._helpers import build_file_content


TOKENS = {"NAME": "demo-lib", "IMPORT": "demo_lib", "UPPER": "DEMO_LIB", "YEAR": "2026", "ABOUT": "the about text"}


def test_an_empty_file_has_no_content_and_no_source_is_read(tmp_path: Path) -> None:
    assert build_file_content({"target": "a", "kind": "empty"}, tmp_path, TOKENS) == b""


def test_a_copy_is_the_template_byte_for_byte(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": b"keep @@NAME@@\r\n\xff\xfe\x00\n"})

    content = build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "copy"}, root, TOKENS)

    assert content == b"keep @@NAME@@\r\n\xff\xfe\x00\n"


def test_the_kind_tokens_fills_the_tokens_in(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": "(c) @@YEAR@@ @@NAME@@\n"})

    content = build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "tokens"}, root, TOKENS)

    assert content == b"(c) 2026 demo-lib\n"


def test_the_kind_fill_fills_the_tokens_in_and_leaves_the_todo_for_the_author(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": "# @@NAME@@\nTODO(simplibs) write it\n"})

    content = build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "fill"}, root, TOKENS)

    assert content == b"# demo-lib\nTODO(simplibs) write it\n"


def test_the_two_kinds_that_fill_in_give_the_same_content_for_the_same_template(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": "@@UPPER@@ TODO(simplibs)\n"})

    as_tokens = build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "tokens"}, root, TOKENS)
    as_fill = build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "fill"}, root, TOKENS)

    assert as_tokens == as_fill == b"DEMO_LIB TODO(simplibs)\n"


@pytest.mark.parametrize("kind", ["tokens", "fill"])
def test_the_line_ends_of_the_template_stay_as_they_are(make_templates: Callable[..., Path], kind: str) -> None:
    root = make_templates(None, {"files/a.tmpl": b"a\r\n@@NAME@@\nb\r\n"})

    assert build_file_content({"source": "files/a.tmpl", "target": "a", "kind": kind}, root, TOKENS) == b"a\r\ndemo-lib\nb\r\n"


@pytest.mark.parametrize("kind", ["tokens", "fill"])
def test_letters_outside_ascii_go_through_utf8_both_ways(make_templates: Callable[..., Path], kind: str) -> None:
    root = make_templates(None, {"files/a.tmpl": "příliš @@NAME@@ žluťoučký\n"})

    assert build_file_content({"source": "files/a.tmpl", "target": "a", "kind": kind}, root, TOKENS) == "příliš demo-lib žluťoučký\n".encode("utf-8")


def test_a_template_without_tokens_comes_out_the_same_for_every_kind(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": "plain\n"})

    contents = [build_file_content({"source": "files/a.tmpl", "target": "a", "kind": kind}, root, TOKENS) for kind in ("copy", "tokens", "fill")]

    assert contents == [b"plain\n", b"plain\n", b"plain\n"]


@pytest.mark.parametrize("kind", ["tokens", "fill"])
def test_a_token_that_does_not_exist_is_refused_and_the_template_is_named(make_templates: Callable[..., Path], kind: str) -> None:
    root = make_templates(None, {"files/a.tmpl": "@@MISSING@@\n"})

    with pytest.raises(GuideError) as caught:
        build_file_content({"source": "files/a.tmpl", "target": "a", "kind": kind}, root, TOKENS)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR"
    assert caught.value.what == "A template uses a token that does not exist, in the template 'files/a.tmpl'."


def test_a_copy_does_not_look_at_the_tokens_so_an_unknown_one_is_no_error(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": "@@MISSING@@\n"})

    assert build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "copy"}, root, TOKENS) == b"@@MISSING@@\n"


def test_the_source_is_read_below_the_root_that_was_given(make_templates: Callable[..., Path], tmp_path: Path) -> None:
    root = make_templates(None, {"files/a.tmpl": "in the root\n"})
    other = tmp_path / "other"
    (other / "files").mkdir(parents=True)
    (other / "files" / "a.tmpl").write_bytes(b"in the other\n")

    assert build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "copy"}, other, TOKENS) == b"in the other\n"
    assert build_file_content({"source": "files/a.tmpl", "target": "a", "kind": "copy"}, root, TOKENS) == b"in the root\n"


def test_the_entry_and_the_tokens_are_not_changed(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/a.tmpl": "@@NAME@@"})
    entry = {"source": "files/a.tmpl", "target": "a", "kind": "fill"}
    tokens = dict(TOKENS)

    build_file_content(entry, root, tokens)

    assert entry == {"source": "files/a.tmpl", "target": "a", "kind": "fill"}
    assert tokens == TOKENS

from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest._validations._validate_template_entry import _validate_template_entry


FILES = {"files/a.tmpl": "a", "files/.hidden.tmpl": "h"}

ACCEPTED = [
    pytest.param({"source": "files/a.tmpl", "target": "a.txt", "kind": "copy"}, id="copy"),
    pytest.param({"source": "files/a.tmpl", "target": "a.txt", "kind": "tokens"}, id="tokens"),
    pytest.param({"source": "files/a.tmpl", "target": "a.txt", "kind": "fill"}, id="fill"),
    pytest.param({"source": "files/.hidden.tmpl", "target": ".hidden", "kind": "copy"}, id="a-source-that-begins-with-a-dot"),
    pytest.param({"source": "files/a.tmpl", "target": "src/simplibs/@@IMPORT@@/a.py", "kind": "fill"}, id="a-token-in-the-target"),
    pytest.param({"target": "empty.txt", "kind": "empty"}, id="empty-without-a-source"),
    pytest.param({"source": "files/missing.tmpl", "target": "a.txt", "kind": "copy", "status": "pending"}, id="pending-with-a-source-that-does-not-exist"),
    pytest.param({"target": "a.txt", "kind": "copy", "status": "pending"}, id="pending-without-a-source"),
    pytest.param({"source": "../x", "target": "a.txt", "kind": "copy", "status": "pending"}, id="pending-with-a-source-that-is-not-checked-yet"),
    pytest.param({"source": "files/a.tmpl", "target": "a.txt", "kind": "empty", "status": "pending"}, id="pending-empty-with-a-source"),
]

# entry -> a part of the sentence that says which rule it broke (the error is the same card for all of them)
REFUSED = [
    pytest.param("a.txt", "a `[[template]]` entry is not a table", id="a-text-instead-of-a-table"),
    pytest.param(None, "a `[[template]]` entry is not a table", id="none"),
    pytest.param(["a"], "a `[[template]]` entry is not a table", id="a-list"),
    pytest.param({"source": "files/a.tmpl", "kind": "copy"}, "`target` is missing or is not a text", id="no-target"),
    pytest.param({"source": "files/a.tmpl", "target": 5, "kind": "copy"}, "`target` is missing or is not a text", id="target-is-not-a-text"),
    pytest.param({"source": "files/a.tmpl", "target": "../a", "kind": "copy"}, "`target` is not a relative path", id="target-leaves-the-folder"),
    pytest.param({"source": "files/a.tmpl", "target": "/a", "kind": "copy"}, "`target` is not a relative path", id="target-is-absolute"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "copy", "status": "done"}, "the `status` is unknown", id="status-done"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "copy", "status": "Pending"}, "the `status` is unknown", id="status-in-another-case"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "copy", "status": ""}, "the `status` is unknown", id="status-empty"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "copy", "status": 5}, "the `status` is unknown", id="status-int"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "copy", "status": True}, "the `status` is unknown", id="status-bool"),
    pytest.param({"source": "files/a.tmpl", "target": "a"}, "the `kind` is unknown", id="no-kind"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "COPY"}, "the `kind` is unknown", id="kind-in-another-case"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": ""}, "the `kind` is unknown", id="kind-empty"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": 5}, "the `kind` is unknown", id="kind-int"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": ["copy"]}, "the `kind` is unknown", id="kind-list"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "other", "status": "pending"}, "the `kind` is unknown", id="pending-with-an-unknown-kind"),
    pytest.param({"source": "files/a.tmpl", "target": "../a", "kind": "copy", "status": "pending"}, "`target` is not a relative path", id="pending-with-an-unsafe-target"),
    pytest.param({"source": "files/a.tmpl", "target": "a", "kind": "empty"}, "an `empty` entry has a `source`", id="empty-with-a-source"),
    pytest.param({"source": "", "target": "a", "kind": "empty"}, "an `empty` entry has a `source`", id="empty-with-an-empty-source"),
    pytest.param({"target": "a", "kind": "copy"}, "`source` is missing or is not a text", id="no-source"),
    pytest.param({"source": 5, "target": "a", "kind": "copy"}, "`source` is missing or is not a text", id="source-is-not-a-text"),
    pytest.param({"source": "", "target": "a", "kind": "copy"}, "`source` is missing or is not a text", id="source-is-empty"),
    pytest.param({"source": "../a.tmpl", "target": "a", "kind": "copy"}, "`source` is not a relative path", id="source-leaves-the-folder"),
    pytest.param({"source": "/files/a.tmpl", "target": "a", "kind": "copy"}, "`source` is not a relative path", id="source-is-absolute"),
]


@pytest.mark.parametrize("entry", ACCEPTED)
def test_an_entry_that_follows_the_rules_passes_and_nothing_is_returned(make_templates: Callable[..., Path], entry: dict[str, str]) -> None:
    root = make_templates(None, FILES)

    assert _validate_template_entry(entry, root) is None


@pytest.mark.parametrize(("entry", "fragment"), REFUSED)
def test_an_entry_that_breaks_a_rule_is_refused_with_the_sentence_of_that_rule(make_templates: Callable[..., Path], entry: object, fragment: str) -> None:
    root = make_templates(None, FILES)

    with pytest.raises(GuideError) as caught:
        _validate_template_entry(entry, root)

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"
    assert fragment in caught.value.what


def test_an_entry_that_is_not_a_table_is_shown_as_it_is_written(make_templates: Callable[..., Path]) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_template_entry("a.txt", make_templates(None, FILES))

    assert caught.value.value == "'a.txt'"


def test_the_error_names_the_target_of_the_entry(make_templates: Callable[..., Path]) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_template_entry({"source": "files/a.tmpl", "target": "docs/a.txt", "kind": "unknown"}, make_templates(None, FILES))

    assert caught.value.value == "docs/a.txt"


def test_an_entry_without_a_target_is_named_with_a_question_mark(make_templates: Callable[..., Path]) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_template_entry({"kind": "copy"}, make_templates(None, FILES))

    assert caught.value.value == "?"


def test_the_error_of_an_unknown_kind_lists_the_kinds_in_alphabetical_order(make_templates: Callable[..., Path]) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_template_entry({"target": "a", "kind": "x"}, make_templates(None, FILES))

    assert caught.value.expected == "one of `copy`, `empty`, `fill`, `tokens`"


def test_the_error_of_an_unknown_status_names_the_one_that_is_known(make_templates: Callable[..., Path]) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_template_entry({"target": "a", "kind": "empty", "status": "x"}, make_templates(None, FILES))

    assert caught.value.expected == "`pending`, or no `status` key"


def test_a_source_that_does_not_exist_is_refused_with_its_own_error(make_templates: Callable[..., Path]) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_template_entry({"source": "files/missing.tmpl", "target": "a", "kind": "copy"}, make_templates(None, FILES))

    assert caught.value.error_name == "GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR"
    assert caught.value.value == "files/missing.tmpl"


def test_a_folder_in_the_place_of_a_source_counts_as_missing(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, FILES)
    (root / "files" / "folder.tmpl").mkdir()

    with pytest.raises(GuideError) as caught:
        _validate_template_entry({"source": "files/folder.tmpl", "target": "a", "kind": "copy"}, root)

    assert caught.value.error_name == "GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR"


def test_the_entry_is_not_changed(make_templates: Callable[..., Path]) -> None:
    entry = {"source": "files/a.tmpl", "target": "a.txt", "kind": "copy"}
    root = make_templates(None, FILES)

    _validate_template_entry(entry, root)

    assert entry == {"source": "files/a.tmpl", "target": "a.txt", "kind": "copy"}

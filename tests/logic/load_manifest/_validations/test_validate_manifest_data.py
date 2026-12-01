from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest._validations import validate_manifest_data


FILES = {"files/a.tmpl": "a", "files/b.tmpl": "b"}


def valid_data() -> dict[str, Any]:
    return {
        "tokens": {"NAME": "the name", "IMPORT": "the import name"},
        "template": [
            {"source": "files/a.tmpl", "target": "a.txt", "kind": "copy"},
            {"source": "files/b.tmpl", "target": "b.txt", "kind": "fill"},
            {"target": "empty.txt", "kind": "empty"},
        ],
        "folder": [{"target": "docs"}],
    }


def without(key: str) -> dict[str, Any]:
    data = valid_data()
    del data[key]
    return data


def with_value(key: str, value: object) -> dict[str, Any]:
    data = valid_data()
    data[key] = value
    return data


def with_template(entry: object) -> dict[str, Any]:
    data = valid_data()
    data["template"].append(entry)
    return data


def with_two_pending() -> dict[str, Any]:
    data = with_template({"target": "x.txt", "kind": "empty", "status": "pending"})
    data["template"].append({"target": "x.txt", "kind": "empty", "status": "pending"})
    return data


def with_folder(entry: object) -> dict[str, Any]:
    data = valid_data()
    data["folder"].append(entry)
    return data


# The data that pass
ACCEPTED = [
    pytest.param(valid_data(), id="a-complete-manifest"),
    pytest.param(without("folder"), id="no-folders"),
    pytest.param(with_value("folder", []), id="an-empty-list-of-folders"),
    pytest.param(with_value("tokens", {"NAME": "x"}), id="one-token"),
    pytest.param(with_value("tokens", {"A": "x", "ABCDEFG": "y"}), id="tokens-of-any-length-in-capitals"),
    pytest.param(with_value("template", [{"target": "a", "kind": "empty"}]), id="one-template-only"),
    pytest.param(with_template({"source": "files/missing.tmpl", "target": "later.txt", "kind": "copy", "status": "pending"}), id="a-pending-template-without-its-file"),
    pytest.param({**valid_data(), "title": "anything"}, id="a-section-that-the-rules-do-not-know"),
]

# data -> the label of the error and a part of its sentence
REFUSED = [
    pytest.param(without("tokens"), "[tokens]", "the section `[tokens]` is missing", id="no-tokens"),
    pytest.param(with_value("tokens", {}), "[tokens]", "the section `[tokens]` is missing", id="empty-tokens"),
    pytest.param(with_value("tokens", ["NAME"]), "[tokens]", "the section `[tokens]` is missing", id="tokens-as-a-list"),
    pytest.param(with_value("tokens", "NAME"), "[tokens]", "the section `[tokens]` is missing", id="tokens-as-a-text"),
    pytest.param(with_value("tokens", {"name": "x"}), "[tokens]", "a name that is not in capitals", id="a-token-in-lowercase"),
    pytest.param(with_value("tokens", {"Name": "x"}), "[tokens]", "a name that is not in capitals", id="a-token-with-a-capital-only-at-the-start"),
    pytest.param(with_value("tokens", {"NAME2": "x"}), "[tokens]", "a name that is not in capitals", id="a-token-with-a-digit"),
    pytest.param(with_value("tokens", {"NA_ME": "x"}), "[tokens]", "a name that is not in capitals", id="a-token-with-an-underscore"),
    pytest.param(with_value("tokens", {"NAME": "x", "other": "y"}), "[tokens]", "a name that is not in capitals", id="one-bad-token-among-good-ones"),
    pytest.param(with_value("tokens", {"": "x"}), "[tokens]", "a name that is not in capitals", id="an-empty-token-name"),
    pytest.param(without("template"), "[[template]]", "there is no `[[template]]` entry", id="no-templates"),
    pytest.param(with_value("template", []), "[[template]]", "there is no `[[template]]` entry", id="an-empty-list-of-templates"),
    pytest.param(with_value("template", {"target": "a"}), "[[template]]", "there is no `[[template]]` entry", id="templates-as-a-table"),
    pytest.param(with_value("template", "a"), "[[template]]", "there is no `[[template]]` entry", id="templates-as-a-text"),
    pytest.param(with_value("folder", {"target": "docs"}), "[[folder]]", "`folder` is not a list of entries", id="folders-as-a-table"),
    pytest.param(with_value("folder", "docs"), "[[folder]]", "`folder` is not a list of entries", id="folders-as-a-text"),
    pytest.param(with_template("a.txt"), "'a.txt'", "a `[[template]]` entry is not a table", id="a-template-entry-that-is-not-a-table"),
    pytest.param(with_template({"target": "c.txt", "kind": "nope"}), "c.txt", "the `kind` is unknown", id="a-template-entry-with-an-unknown-kind"),
    pytest.param(with_folder("docs"), "'docs'", "a `[[folder]]` entry is not a table", id="a-folder-entry-that-is-not-a-table"),
    pytest.param(with_folder({"target": "../x"}), "../x", "`target` is not a relative path", id="a-folder-target-that-leaves-the-folder"),
    pytest.param(with_folder({}), "?", "`target` is missing or is not a text", id="a-folder-entry-without-a-target"),
]

# data -> the target that is written twice
REPEATED = [
    pytest.param(with_template({"source": "files/a.tmpl", "target": "a.txt", "kind": "copy"}), "a.txt", id="two-templates"),
    pytest.param(with_template({"target": "docs", "kind": "empty"}), "docs", id="a-template-and-a-folder"),
    pytest.param(with_folder({"target": "docs"}), "docs", id="two-folders"),
    pytest.param(with_folder({"target": "a.txt"}), "a.txt", id="a-folder-and-a-template"),
    pytest.param(with_template({"source": "files/a.tmpl", "target": "a.txt", "kind": "copy", "status": "pending"}), "a.txt", id="a-pending-template-and-an-active-one"),
    pytest.param(with_two_pending(), "x.txt", id="two-pending-templates"),
]


@pytest.mark.parametrize("data", ACCEPTED)
def test_a_manifest_that_follows_the_rules_passes_and_nothing_is_returned(make_templates: Callable[..., Path], data: dict[str, Any]) -> None:
    root = make_templates(None, FILES)

    assert validate_manifest_data(data, root) is None


@pytest.mark.parametrize(("data", "label", "fragment"), REFUSED)
def test_a_manifest_that_breaks_a_rule_is_refused(make_templates: Callable[..., Path], data: dict[str, Any], label: str, fragment: str) -> None:
    root = make_templates(None, FILES)

    with pytest.raises(GuideError) as caught:
        validate_manifest_data(data, root)

    assert caught.value.error_name in {"GUIDE_MANIFEST_ENTRY_ERROR", "GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR"}
    assert caught.value.value == label
    assert fragment in caught.value.what


def test_a_source_that_does_not_exist_has_the_error_of_a_missing_template(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, FILES)

    with pytest.raises(GuideError) as caught:
        validate_manifest_data(with_template({"source": "files/missing.tmpl", "target": "c.txt", "kind": "copy"}), root)

    assert caught.value.error_name == "GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR"


@pytest.mark.parametrize(("data", "target"), REPEATED)
def test_a_target_that_is_written_twice_is_refused(make_templates: Callable[..., Path], data: dict[str, Any], target: str) -> None:
    root = make_templates(None, FILES)

    with pytest.raises(GuideError) as caught:
        validate_manifest_data(data, root)

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"
    assert "the `target` is listed twice" in caught.value.what
    assert caught.value.value == target


def test_the_data_are_not_changed(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, FILES)
    data = valid_data()

    validate_manifest_data(data, root)

    assert data == valid_data()


def test_the_sources_are_looked_for_below_the_root_that_was_given(make_templates: Callable[..., Path], tmp_path: Path) -> None:
    root_with_the_files = make_templates(None, FILES)
    root_without_them = tmp_path / "empty"
    root_without_them.mkdir()

    assert validate_manifest_data(valid_data(), root_with_the_files) is None
    with pytest.raises(GuideError) as caught:
        validate_manifest_data(valid_data(), root_without_them)

    assert caught.value.error_name == "GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR"

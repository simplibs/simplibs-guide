from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest import find_templates_root, load_manifest


MANIFEST = """
[tokens]
NAME = "the name"
IMPORT = "the import name"
UPPER = "the upper name"

[[template]]
source = "files/a.tmpl"
target = "a.txt"
kind = "copy"

[[template]]
source = "files/b.tmpl"
target = "src/simplibs/@@IMPORT@@/b.py"
kind = "fill"

[[template]]
target = "empty.txt"
kind = "empty"

[[template]]
source = "files/later.tmpl"
target = "later.txt"
kind = "copy"
status = "pending"

[[folder]]
target = "docs"

[[folder]]
target = "__DOC__/_tools"
"""

FILES = {"files/a.tmpl": "a", "files/b.tmpl": "b"}


def test_the_tokens_come_in_the_order_of_the_manifest(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)

    assert load_manifest(root)["tokens"] == ["NAME", "IMPORT", "UPPER"]


def test_the_templates_keep_their_keys_and_their_order(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)

    assert load_manifest(root)["templates"] == [
        {"source": "files/a.tmpl", "target": "a.txt", "kind": "copy"},
        {"source": "files/b.tmpl", "target": "src/simplibs/@@IMPORT@@/b.py", "kind": "fill"},
        {"target": "empty.txt", "kind": "empty"},
    ]


def test_an_entry_that_is_pending_is_not_among_the_templates(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)

    targets = [entry["target"] for entry in load_manifest(root)["templates"]]

    assert "later.txt" not in targets


def test_the_folders_are_the_targets_in_their_order(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)

    assert load_manifest(root)["folders"] == ["docs", "__DOC__/_tools"]


def test_a_manifest_without_folders_gives_no_folders(make_templates: Callable[..., Path]) -> None:
    root = make_templates('[tokens]\nNAME = "x"\n\n[[template]]\ntarget = "a"\nkind = "empty"\n')

    assert load_manifest(root)["folders"] == []


def test_the_result_has_exactly_the_three_keys(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)

    assert list(load_manifest(root)) == ["tokens", "templates", "folders"]


def test_the_root_can_be_given_as_a_keyword(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)

    assert load_manifest(templates_root=root) == load_manifest(root)


def test_every_call_reads_the_file_again_and_gives_new_lists(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)
    first = load_manifest(root)
    first["tokens"].append("CHANGED")
    first["templates"][0]["target"] = "changed"

    again = load_manifest(root)

    assert again["tokens"] == ["NAME", "IMPORT", "UPPER"]
    assert again["templates"][0]["target"] == "a.txt"


def test_without_a_root_the_templates_of_the_installed_package_are_read() -> None:
    assert load_manifest() == load_manifest(find_templates_root())


def test_the_manifest_of_the_package_lists_the_five_tokens_of_the_system() -> None:
    assert sorted(load_manifest()["tokens"]) == sorted(["NAME", "IMPORT", "UPPER", "YEAR", "ABOUT"])


def test_a_missing_manifest_is_refused(make_templates: Callable[..., Path]) -> None:
    root = make_templates()

    with pytest.raises(GuideError) as caught:
        load_manifest(root)

    assert caught.value.error_name == "GUIDE_MANIFEST_MISSING_ERROR"


def test_a_manifest_that_is_not_toml_is_refused(make_templates: Callable[..., Path]) -> None:
    root = make_templates("a = = 1\n")

    with pytest.raises(GuideError) as caught:
        load_manifest(root)

    assert caught.value.error_name == "GUIDE_MANIFEST_UNREADABLE_ERROR"


def test_an_entry_that_breaks_a_rule_is_refused_before_anything_is_returned(make_templates: Callable[..., Path]) -> None:
    root = make_templates('[tokens]\nNAME = "x"\n\n[[template]]\ntarget = "a"\nkind = "unknown"\n')

    with pytest.raises(GuideError) as caught:
        load_manifest(root)

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"


def test_a_source_that_does_not_exist_is_refused(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, {"files/a.tmpl": "a"})      # files/b.tmpl is missing

    with pytest.raises(GuideError) as caught:
        load_manifest(root)

    assert caught.value.error_name == "GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR"
    assert caught.value.value == "files/b.tmpl"


def test_the_source_of_a_pending_entry_may_be_missing(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST, FILES)      # files/later.tmpl does not exist, and the entry is pending

    assert len(load_manifest(root)["templates"]) == 3

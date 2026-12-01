from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library import plan_scaffold


def test_the_plan_holds_the_folders_and_the_files_with_the_tokens_filled_in(small_templates: Path) -> None:
    plan = plan_scaffold("simplibs-demo-lib", 2026, small_templates)

    assert plan == {
        "folders": ["docs", "__DOC__/DEMO_LIB"],
        "files": {
            "copy.bin": b"keep @@NAME@@ as it is\r\n\xff\xfe\n",
            "src/simplibs/demo_lib/mod.py": b"name=demo-lib import=demo_lib upper=DEMO_LIB year=2026\n",
            "docs/demo-lib.md": b"# demo-lib\n\nAbout text, with @@NAME@@ left alone.\n\nTODO(simplibs) write the rest\n",
            "empty.txt": b"",
        },
    }


def test_the_files_come_in_the_order_of_the_manifest(small_templates: Path) -> None:
    plan = plan_scaffold("simplibs-demo-lib", 2026, small_templates)

    assert list(plan["files"]) == ["copy.bin", "src/simplibs/demo_lib/mod.py", "docs/demo-lib.md", "empty.txt"]


def test_an_entry_that_is_pending_is_not_in_the_plan(small_templates: Path) -> None:
    assert "later.txt" not in plan_scaffold("simplibs-demo-lib", 2026, small_templates)["files"]


def test_the_year_is_written_as_the_year_that_was_given(small_templates: Path) -> None:
    plan = plan_scaffold("simplibs-demo-lib", 1999, small_templates)

    assert plan["files"]["src/simplibs/demo_lib/mod.py"].endswith(b"year=1999\n")


def test_a_one_word_name_has_the_same_value_in_every_shape(small_templates: Path) -> None:
    plan = plan_scaffold("simplibs-anchor", 2026, small_templates)

    assert plan["files"]["src/simplibs/anchor/mod.py"] == b"name=anchor import=anchor upper=ANCHOR year=2026\n"
    assert plan["folders"] == ["docs", "__DOC__/ANCHOR"]


def test_the_text_of_the_about_template_is_not_searched_for_tokens_again(small_templates: Path) -> None:
    plan = plan_scaffold("simplibs-demo-lib", 2026, small_templates)

    assert b"About text, with @@NAME@@ left alone." in plan["files"]["docs/demo-lib.md"]


def test_a_copy_keeps_its_tokens_and_its_bytes(small_templates: Path) -> None:
    assert plan_scaffold("simplibs-demo-lib", 2026, small_templates)["files"]["copy.bin"] == b"keep @@NAME@@ as it is\r\n\xff\xfe\n"


def test_the_arguments_can_be_given_as_keywords(small_templates: Path) -> None:
    assert plan_scaffold(folder_name="simplibs-a", year=2026, templates_root=small_templates)["folders"] == ["docs", "__DOC__/A"]


def test_every_call_gives_a_new_plan(small_templates: Path) -> None:
    first = plan_scaffold("simplibs-demo-lib", 2026, small_templates)
    first["folders"].append("changed")
    first["files"]["new.txt"] = b"x"

    again = plan_scaffold("simplibs-demo-lib", 2026, small_templates)

    assert "changed" not in again["folders"]
    assert "new.txt" not in again["files"]


def test_nothing_is_written_to_the_disk(small_templates: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    work = tmp_path / "work"
    work.mkdir()
    monkeypatch.chdir(work)

    plan_scaffold("simplibs-demo-lib", 2026, small_templates)

    assert list(work.iterdir()) == []


@pytest.mark.parametrize("folder", ["demo", "Simplibs-demo", "simplibs-Demo", "simplibs-class", "simplibs-", None])
def test_a_name_that_is_not_valid_is_refused(small_templates: Path, folder: object) -> None:
    with pytest.raises(GuideError) as caught:
        plan_scaffold(folder, 2026, small_templates)  # type: ignore[arg-type]

    assert caught.value.error_name in {"GUIDE_NAMES_MISSING_PREFIX_ERROR", "GUIDE_NAMES_INVALID_NAME_ERROR", "GUIDE_NAMES_KEYWORD_NAME_ERROR"}


def test_the_name_is_checked_before_the_templates_are_read(make_templates: Callable[..., Path]) -> None:
    root = make_templates()      # no manifest, no about template

    with pytest.raises(GuideError) as caught:
        plan_scaffold("not-a-library", 2026, root)

    assert caught.value.error_name == "GUIDE_NAMES_MISSING_PREFIX_ERROR"


def test_a_missing_about_template_is_refused(make_templates: Callable[..., Path]) -> None:
    root = make_templates('[tokens]\nNAME = "x"\n\n[[template]]\ntarget = "a"\nkind = "empty"\n')

    with pytest.raises(GuideError) as caught:
        plan_scaffold("simplibs-demo", 2026, root)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR"


def test_a_missing_manifest_is_refused(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    with pytest.raises(GuideError) as caught:
        plan_scaffold("simplibs-demo", 2026, root)

    assert caught.value.error_name == "GUIDE_MANIFEST_MISSING_ERROR"


def test_a_broken_manifest_is_refused(make_templates: Callable[..., Path]) -> None:
    root = make_templates('[tokens]\nNAME = "x"\n\n[[template]]\ntarget = "a"\nkind = "nope"\n', {"files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    with pytest.raises(GuideError) as caught:
        plan_scaffold("simplibs-demo", 2026, root)

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"


MANIFEST_WITH = """
[tokens]
NAME = "x"

[[template]]
source = "files/a.tmpl"
target = "{target}"
kind = "tokens"
{folder}
"""


def test_a_token_that_does_not_exist_in_a_template_is_refused_and_the_template_is_named(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST_WITH.format(target="a.txt", folder=""), {"files/a.tmpl": "@@NOPE@@", "files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    with pytest.raises(GuideError) as caught:
        plan_scaffold("simplibs-demo", 2026, root)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR"
    assert caught.value.what == "A template uses a token that does not exist, in the template 'files/a.tmpl'."


def test_a_token_that_does_not_exist_in_a_target_is_refused_and_the_target_is_named(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST_WITH.format(target="@@NOPE@@/a.txt", folder=""), {"files/a.tmpl": "x", "files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    with pytest.raises(GuideError) as caught:
        plan_scaffold("simplibs-demo", 2026, root)

    assert caught.value.what == "A template uses a token that does not exist, in the target '@@NOPE@@/a.txt'."


def test_a_token_that_does_not_exist_in_a_folder_is_refused_and_the_folder_is_named(make_templates: Callable[..., Path]) -> None:
    root = make_templates(MANIFEST_WITH.format(target="a.txt", folder='\n[[folder]]\ntarget = "@@NOPE@@"\n'), {"files/a.tmpl": "x", "files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    with pytest.raises(GuideError) as caught:
        plan_scaffold("simplibs-demo", 2026, root)

    assert caught.value.what == "A template uses a token that does not exist, in the folder '@@NOPE@@'."


def test_the_five_tokens_of_the_system_are_known(make_templates: Callable[..., Path]) -> None:
    manifest = '[tokens]\nNAME = "x"\n\n[[template]]\nsource = "files/a.tmpl"\ntarget = "a.txt"\nkind = "tokens"\n'
    root = make_templates(manifest, {"files/a.tmpl": "@@NAME@@|@@IMPORT@@|@@UPPER@@|@@YEAR@@|@@ABOUT@@", "files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    assert plan_scaffold("simplibs-a-b", 2026, root)["files"]["a.txt"] == b"a-b|a_b|A_B|2026|about"


def test_without_a_root_the_templates_of_the_installed_package_are_used() -> None:
    plan = plan_scaffold("simplibs-demo", 2026)

    assert ".gitignore" in plan["files"]
    assert b"Copyright (c) 2026" in plan["files"]["LICENSE"]

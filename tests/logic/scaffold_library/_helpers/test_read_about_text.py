from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest import find_templates_root
from simplibs.guide.logic.scaffold_library._helpers import read_about_text


def test_the_text_of_the_about_template_is_returned(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/ABOUT_SIMPLIBS.md.tmpl": "About the system.\n"})

    assert read_about_text(root) == "About the system.\n"


def test_the_text_is_returned_unchanged_with_tokens_line_ends_and_letters(make_templates: Callable[..., Path]) -> None:
    text = "A @@NAME@@ left alone\r\nand příliš žluťoučký\n"
    root = make_templates(None, {"files/ABOUT_SIMPLIBS.md.tmpl": text})

    assert read_about_text(root) == text


def test_an_empty_template_gives_an_empty_text(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/ABOUT_SIMPLIBS.md.tmpl": ""})

    assert read_about_text(root) == ""


def test_a_missing_template_is_refused_with_its_own_error(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {"files/other.tmpl": "x"})

    with pytest.raises(GuideError) as caught:
        read_about_text(root)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR"
    assert caught.value.value == str(root / "files" / "ABOUT_SIMPLIBS.md.tmpl")


def test_a_folder_in_the_place_of_the_template_counts_as_missing(make_templates: Callable[..., Path]) -> None:
    root = make_templates(None, {})
    (root / "files" / "ABOUT_SIMPLIBS.md.tmpl").mkdir(parents=True)

    with pytest.raises(GuideError) as caught:
        read_about_text(root)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR"


def test_the_text_of_the_installed_package_is_read_when_the_root_is_the_real_one() -> None:
    assert read_about_text(find_templates_root()).strip() != ""

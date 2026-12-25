import importlib
from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.check_library import check_library
from simplibs.guide.logic.scaffold_library import scaffold_library


check_library_module = importlib.import_module("simplibs.guide.logic.check_library.check_library")

# A skeleton of two files that need no author: a copy and an empty file; a pending entry stands between the real ones
PLAIN_MANIFEST = """
[tokens]
NAME = "x"
IMPORT = "x"
UPPER = "x"
YEAR = "x"
ABOUT = "x"

[[template]]
source = "files/a.tmpl"
target = "a.txt"
kind = "copy"

[[template]]
source = "files/later.tmpl"
target = "later.txt"
kind = "copy"
status = "pending"

[[template]]
source = "files/b.tmpl"
target = "b.txt"
kind = "copy"

[[template]]
source = "files/c.tmpl"
target = "src/simplibs/@@IMPORT@@/c.py"
kind = "tokens"

[[template]]
target = "py.typed"
kind = "empty"
"""

PLAIN_FILES = {
    "files/a.tmpl": "template a\n",
    "files/b.tmpl": "template b\n",
    "files/c.tmpl": "name = '@@NAME@@'\n",
    "files/ABOUT_SIMPLIBS.md.tmpl": "about\n",
}


@pytest.fixture
def plain(make_templates: Callable[..., Path]) -> Path:
    """A templates folder whose skeleton has nothing for an author to fill in, so a fresh library has no finding."""
    return make_templates(PLAIN_MANIFEST, PLAIN_FILES)


@pytest.fixture
def library(tmp_path: Path, plain: Path) -> Path:
    """A fresh library `simplibs-demo` made from the plain templates."""
    folder = tmp_path / "simplibs-demo"
    scaffold_library(folder, year=2026, templates_root=plain)
    return folder


def checks_of(findings: list[dict[str, str]]) -> list[str]:
    return [finding["check"] for finding in findings]


def test_a_fresh_library_has_nothing_to_report(library: Path, plain: Path) -> None:
    assert check_library(library, templates_root=plain) == []


def test_a_copy_that_was_changed_is_a_finding(library: Path, plain: Path) -> None:
    (library / "a.txt").write_bytes(b"my own version\n")

    assert check_library(library, templates_root=plain) == [
        {
            "id": "file-differs:a.txt",
            "check": "file-differs",
            "path": "a.txt",
            "message": "the file is not identical to its template (kind `copy`)",
        }
    ]


def test_a_file_that_was_deleted_is_a_finding(library: Path, plain: Path) -> None:
    (library / "b.txt").unlink()

    assert [(finding["check"], finding["path"]) for finding in check_library(library, templates_root=plain)] == [("missing-file", "b.txt")]


def test_a_file_that_the_author_fills_in_may_differ_from_its_template(library: Path, plain: Path) -> None:
    (library / "src" / "simplibs" / "demo" / "c.py").write_bytes(b"my own code\n")

    assert check_library(library, templates_root=plain) == []


def test_the_kinds_stay_with_their_files_when_a_pending_entry_stands_between_them(library: Path, plain: Path) -> None:
    (library / "b.txt").write_bytes(b"changed\n")                                      # the file after the pending entry
    (library / "src" / "simplibs" / "demo" / "c.py").write_bytes(b"changed\n")        # a file of the kind that may differ
    (library / "py.typed").write_bytes(b"changed")                                     # the last one, of the kind empty

    assert [(finding["check"], finding["path"]) for finding in check_library(library, templates_root=plain)] == [
        ("file-differs", "b.txt"),
        ("file-differs", "py.typed"),
    ]


def test_a_pending_entry_does_not_need_its_file(library: Path, plain: Path) -> None:
    assert not (library / "later.txt").exists()
    assert check_library(library, templates_root=plain) == []


def test_an_init_in_the_namespace_is_a_finding(library: Path, plain: Path) -> None:
    (library / "src" / "simplibs" / "__init__.py").write_bytes(b"")

    assert checks_of(check_library(library, templates_root=plain)) == ["namespace-init"]


def test_every_check_is_run_and_the_findings_come_in_the_order_of_the_checks(library: Path, plain: Path) -> None:
    (library / "b.txt").unlink()
    (library / "a.txt").write_bytes(b"changed\n")
    (library / "src" / "simplibs" / "__init__.py").write_bytes(b"")
    (library / "README.md").write_text(
        "@@LEFT@@\nTODO(simplibs)\n<!-- comment -->\n<placeholder>\nbadge/python-3.9%2B-blue\n## Installation\n", encoding="utf-8"
    )
    (library / "pyproject.toml").write_text('[project]\nversion = "0.2.0"\nrequires-python = ">=3.11"\ndependencies = ["simplibs-x"]\nclassifiers = ["Typing :: Typed"]\n', encoding="utf-8")
    (library / "CHANGELOG.md").write_text("## [0.1.0] - 2026-01-31\n", encoding="utf-8")
    (library / "LICENSE").write_text("Copyright (c) 2025 A\n", encoding="utf-8")

    assert checks_of(check_library(library, templates_root=plain)) == [
        "missing-file",
        "file-differs",
        "namespace-init",
        "token-left",
        "todo-left",
        "comment-left",
        "placeholder-left",
        "version-differs",
        "python-differs",
        "license-year-differs",
        "typing-differs",
        "coverage-differs",
        "keyword-missing",
        "legend-missing",
        "dependency-differs",
    ]


def test_inside_a_check_the_findings_come_in_the_order_the_folder_was_read(library: Path, plain: Path) -> None:
    (library / "z.md").write_text("TODO(simplibs)", encoding="utf-8")
    (library / "a.md").write_text("TODO(simplibs)", encoding="utf-8")
    (library / "docs").mkdir()
    (library / "docs" / "m.md").write_text("TODO(simplibs)", encoding="utf-8")

    assert [finding["path"] for finding in check_library(library, templates_root=plain)] == ["a.md", "z.md", "docs/m.md"]


def test_the_folders_that_are_not_part_of_the_repository_are_not_searched(library: Path, plain: Path) -> None:
    (library / "__DOC__").mkdir()
    (library / "__DOC__" / "notes.md").write_text("TODO(simplibs) @@NAME@@ <!-- x -->", encoding="utf-8")
    (library / ".venv").mkdir()
    (library / ".venv" / "x.txt").write_text("TODO(simplibs)", encoding="utf-8")

    assert check_library(library, templates_root=plain) == []


def test_the_kinds_are_those_of_the_templates_that_were_given_and_not_of_the_package(tmp_path: Path, make_templates: Callable[..., Path]) -> None:
    manifest = (
        PLAIN_MANIFEST.split("[[template]]")[0]
        + '[[template]]\nsource = "files/a.tmpl"\ntarget = "a.txt"\nkind = "fill"\n\n'
        + '[[template]]\nsource = "files/b.tmpl"\ntarget = "b.txt"\nkind = "fill"\n\n'
        + '[[template]]\ntarget = "e.txt"\nkind = "empty"\n'
    )
    root = make_templates(manifest, PLAIN_FILES)
    folder = tmp_path / "simplibs-demo"
    scaffold_library(folder, year=2026, templates_root=root)
    (folder / "a.txt").write_bytes(b"the author filled this in\n")
    (folder / "b.txt").write_bytes(b"and this\n")

    assert check_library(folder, templates_root=root) == []


def test_the_tokens_of_the_templates_come_from_the_name_of_the_folder(tmp_path: Path, plain: Path) -> None:
    folder = tmp_path / "simplibs-other-name"
    scaffold_library(folder, year=2026, templates_root=plain)

    assert check_library(folder, templates_root=plain) == []
    assert (folder / "src" / "simplibs" / "other_name" / "c.py").is_file()


def test_the_current_folder_can_be_given_as_a_dot(library: Path, plain: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(library)

    assert check_library(Path("."), templates_root=plain) == []


def test_a_path_with_up_steps_is_resolved_before_the_name_is_taken(library: Path, plain: Path) -> None:
    assert check_library(library / "src" / "..", templates_root=plain) == []


def test_a_folder_that_does_not_exist_is_refused(tmp_path: Path, plain: Path) -> None:
    with pytest.raises(GuideError) as caught:
        check_library(tmp_path / "simplibs-nowhere", templates_root=plain)

    assert caught.value.error_name == "GUIDE_CHECK_FOLDER_MISSING_ERROR"


def test_a_file_in_the_place_of_the_folder_is_refused(tmp_path: Path, plain: Path) -> None:
    (tmp_path / "simplibs-file").write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        check_library(tmp_path / "simplibs-file", templates_root=plain)

    assert caught.value.error_name == "GUIDE_CHECK_FOLDER_MISSING_ERROR"


@pytest.mark.parametrize(("name", "error_name"), [("not-a-library", "GUIDE_NAMES_MISSING_PREFIX_ERROR"), ("simplibs-Bad", "GUIDE_NAMES_INVALID_NAME_ERROR"), ("simplibs-class", "GUIDE_NAMES_KEYWORD_NAME_ERROR")])
def test_a_folder_whose_name_is_not_the_name_of_a_library_is_refused(tmp_path: Path, plain: Path, name: str, error_name: str) -> None:
    (tmp_path / name).mkdir()

    with pytest.raises(GuideError) as caught:
        check_library(tmp_path / name, templates_root=plain)

    assert caught.value.error_name == error_name


def test_broken_templates_are_refused(tmp_path: Path, make_templates: Callable[..., Path]) -> None:
    (tmp_path / "simplibs-demo").mkdir()
    root = make_templates("not = = toml", {"files/ABOUT_SIMPLIBS.md.tmpl": "about"})

    with pytest.raises(GuideError) as caught:
        check_library(tmp_path / "simplibs-demo", templates_root=root)

    assert caught.value.error_name == "GUIDE_MANIFEST_UNREADABLE_ERROR"


def test_the_templates_root_is_keyword_only(library: Path, plain: Path) -> None:
    with pytest.raises(TypeError):
        check_library(library, plain)  # type: ignore[misc]


def test_nothing_in_the_folder_is_changed(library: Path, plain: Path) -> None:
    (library / "README.md").write_text("TODO(simplibs)", encoding="utf-8")
    before = {path.relative_to(library).as_posix(): path.read_bytes() for path in library.rglob("*") if path.is_file()}

    check_library(library, templates_root=plain)

    assert {path.relative_to(library).as_posix(): path.read_bytes() for path in library.rglob("*") if path.is_file()} == before


def test_the_templates_of_the_package_are_used_when_no_root_is_given(tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo-lib"
    scaffold_library(folder, year=2026)

    findings = check_library(folder)

    assert {finding["check"] for finding in findings}.isdisjoint({"missing-file", "file-differs", "namespace-init"})


def test_the_current_year_goes_to_the_skeleton_and_does_not_change_the_result(library: Path, plain: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    class FixedDate:
        year = 2099

        @classmethod
        def today(cls) -> "FixedDate":
            return cls()

    monkeypatch.setattr(check_library_module, "date", FixedDate)

    assert check_library(library, templates_root=plain) == []


# A `pyproject.toml` that the checks of facts have nothing to say about; the rules of a test follow it
PYPROJECT = (
    '[project]\nrequires-python = ">=3.11"\nkeywords = ["simplibs-demo"]\n\n'
    '[tool.coverage.run]\nsource = ["simplibs.demo"]\n\n[tool.coverage.report]\nfail_under = 100\n\n'
)


def _write_rules(library: Path, *rules: tuple[str, str]) -> None:
    text = PYPROJECT + "".join(f'[[tool.simplibs-guide.check.ignore]]\npath = "{path}"\nreason = "{reason}"\n\n' for path, reason in rules)
    (library / "pyproject.toml").write_text(text, encoding="utf-8")


def test_a_file_that_a_rule_leaves_out_is_not_searched_by_the_checks_of_the_content(library: Path, plain: Path) -> None:
    (library / "docs").mkdir()
    (library / "docs" / "guide.md").write_text("the token @@NAME@@ and TODO(simplibs)\n", encoding="utf-8")
    assert checks_of(check_library(library, templates_root=plain)) == ["token-left", "todo-left"]

    _write_rules(library, ("docs/**", "the guide names them"))

    assert check_library(library, templates_root=plain) == []


def test_a_rule_does_not_hide_a_missing_file_or_a_changed_copy(library: Path, plain: Path) -> None:
    (library / "b.txt").unlink()
    (library / "a.txt").write_bytes(b"my own version\n")
    _write_rules(library, ("**", "everything"))

    assert sorted(checks_of(check_library(library, templates_root=plain))) == ["file-differs", "missing-file"]


def test_a_rule_that_leaves_out_no_file_is_a_finding(library: Path, plain: Path) -> None:
    _write_rules(library, ("nowhere/**", "a leftover"))

    assert check_library(library, templates_root=plain) == [
        {
            "id": "ignore-unused:pyproject.toml#nowhere/**",
            "check": "ignore-unused",
            "path": "pyproject.toml#nowhere/**",
            "message": "the rule 'nowhere/**' of `[tool.simplibs-guide.check]` matches no file; delete it",
        }
    ]


def test_the_unused_rules_come_last(library: Path, plain: Path) -> None:
    (library / "a.txt").write_bytes(b"my own version\n")
    _write_rules(library, ("nowhere/**", "a leftover"))

    assert checks_of(check_library(library, templates_root=plain)) == ["file-differs", "ignore-unused"]


def test_rules_that_are_written_wrong_stop_the_check(library: Path, plain: Path) -> None:
    (library / "pyproject.toml").write_text("[tool.simplibs-guide.check]\nignore = 'docs/**'\n", encoding="utf-8")

    with pytest.raises(GuideError) as caught:
        check_library(library, templates_root=plain)

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"


def _write_rule_with_checks(library: Path, path: str, checks: str) -> None:
    text = PYPROJECT + '[[tool.simplibs-guide.check.ignore]]\npath = "' + path + '"\nchecks = ' + checks + '\nreason = "meant"\n'
    (library / "pyproject.toml").write_text(text, encoding="utf-8")


def _write_page(library: Path, name: str, text: str) -> None:
    (library / name).parent.mkdir(parents=True, exist_ok=True)
    (library / name).write_text(text, encoding="utf-8")


def test_a_link_to_a_file_that_does_not_exist_is_a_finding(library: Path, plain: Path) -> None:
    _write_page(library, "docs/guide.md", "see [the file](nope.md)\n")

    assert check_library(library, templates_root=plain) == [
        {
            "id": "link-broken:docs/guide.md",
            "check": "link-broken",
            "path": "docs/guide.md",
            "message": "1 x broken link, the first on line 1: 'nope.md' (the file does not exist)",
        }
    ]


def test_a_link_to_a_file_and_a_heading_that_exist_is_no_finding(library: Path, plain: Path) -> None:
    _write_page(library, "README.md", "# Title\n\n[a](docs/guide.md#section) [b](a.txt) [c](#title)\n")
    _write_page(library, "docs/guide.md", "## Section\n")

    assert check_library(library, templates_root=plain) == []


def test_a_rule_that_names_the_check_of_the_links_leaves_the_file_out_of_it(library: Path, plain: Path) -> None:
    _write_page(library, "docs/guide.md", "[a](nope.md)\n")
    _write_rule_with_checks(library, "docs/**", '["link-broken"]')

    assert check_library(library, templates_root=plain) == []


def test_a_rule_without_checks_does_not_touch_the_check_of_the_links(library: Path, plain: Path) -> None:
    _write_page(library, "docs/guide.md", "[a](nope.md)\n")
    _write_rules(library, ("docs/**", "the guides name the tokens"))

    assert checks_of(check_library(library, templates_root=plain)) == ["link-broken"]


def test_a_rule_that_names_the_links_does_not_leave_the_file_out_of_the_other_searches(library: Path, plain: Path) -> None:
    _write_page(library, "docs/guide.md", "[a](nope.md) TODO(simplibs)\n")
    _write_rule_with_checks(library, "docs/**", '["link-broken"]')

    assert checks_of(check_library(library, templates_root=plain)) == ["todo-left"]


def test_a_heading_is_looked_up_in_a_file_that_a_rule_leaves_out(library: Path, plain: Path) -> None:
    _write_page(library, "README.md", "[a](docs/guide.md#section) [b](docs/guide.md#missing)\n")
    _write_page(library, "docs/guide.md", "## Section\n")
    _write_rule_with_checks(library, "docs/**", '["link-broken", "todo-left"]')

    findings = check_library(library, templates_root=plain)

    assert [finding["id"] for finding in findings] == ["link-broken:README.md"]
    assert "'docs/guide.md#missing' (the heading does not exist in that file)" in findings[0]["message"]


def test_a_link_to_a_working_file_is_broken_because_it_is_not_part_of_the_repository(library: Path, plain: Path) -> None:
    _write_page(library, "__DOC__/notes.md", "# Notes\n")
    _write_page(library, "README.md", "[notes](__DOC__/notes.md)\n")

    assert checks_of(check_library(library, templates_root=plain)) == ["link-broken"]


def test_the_findings_of_the_links_come_after_the_facts_and_before_the_unused_rules(library: Path, plain: Path) -> None:
    (library / "LICENSE").write_text("Copyright (c) 2025 A\n", encoding="utf-8")
    _write_page(library, "CHANGELOG.md", "## [0.1.0] - 2026-01-31\n\n[a](nope.md)\n\n## Legend\n")
    _write_rules(library, ("nowhere/**", "a leftover"))
    pyproject = library / "pyproject.toml"
    pyproject.write_text(pyproject.read_text(encoding="utf-8").replace("[project]\n", '[project]\nversion = "0.1.0"\n'), encoding="utf-8")

    assert checks_of(check_library(library, templates_root=plain)) == ["license-year-differs", "link-broken", "ignore-unused"]


def test_a_rule_that_names_a_check_that_does_not_exist_stops_the_check(library: Path, plain: Path) -> None:
    _write_rule_with_checks(library, "docs/**", '["link-brokn"]')

    with pytest.raises(GuideError) as caught:
        check_library(library, templates_root=plain)

    assert caught.value.error_name == "GUIDE_CHECK_IGNORE_INVALID_ERROR"


@pytest.mark.parametrize(
    ("check", "path", "text"),
    [
        ("typing-differs", "pyproject.toml", '[project]\nclassifiers = ["Typing :: Typed"]\n'),
        ("coverage-differs", "pyproject.toml", "[project]\n"),
        ("keyword-missing", "pyproject.toml", "[project]\n"),
        ("legend-missing", "CHANGELOG.md", "# Changelog\n"),
        ("dependency-differs", "README.md", "## Installation\n"),
    ],
)
def test_a_rule_can_switch_off_a_check_of_facts_that_the_author_departs_from(library: Path, plain: Path, check: str, path: str, text: str) -> None:
    rule = f'[[tool.simplibs-guide.check.ignore]]\npath = "{path}"\nchecks = ["{check}"]\nreason = "meant"\n'
    project = PYPROJECT.replace("[project]\n", '[project]\ndependencies = ["simplibs-x"]\n')
    (library / "pyproject.toml").write_text(project, encoding="utf-8")
    (library / path).write_text(text if path != "pyproject.toml" else text, encoding="utf-8")
    assert check in checks_of(check_library(library, templates_root=plain))

    with (library / "pyproject.toml").open("a", encoding="utf-8") as pyproject:
        pyproject.write("\n" + rule)

    assert check not in checks_of(check_library(library, templates_root=plain))

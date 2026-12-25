from datetime import date
from pathlib import Path
# Outers
from ..derive_library_names import derive_name_tokens
from ..load_manifest import load_manifest
from ..scaffold_library import plan_scaffold
# Inners
from ._helpers.checks import check_coverage_agrees, check_dependencies_listed, check_files_exist, check_files_match_template, check_keyword_present, check_legend_present, check_license_year_agrees, check_links_resolve, check_namespace_has_no_init, check_no_comments_left, check_no_placeholders_left, check_no_todo_left, check_no_tokens_left, check_python_agrees, check_typing_agrees, check_version_agrees
from ._helpers.ignore_rules import apply_ignore_rules, find_unused_ignore_rules, read_ignore_rules
from ._helpers.repository import iter_repository_files, read_repository_texts
from ._validations import validate_library_folder_exists
from .types import Finding


def check_library(
    folder: Path,
    *,
    templates_root: Path | None = None,
) -> list[Finding]:
    """Run every check on the folder of a library.

    Args:
        folder: The folder of the library (`.` for the current one).
        templates_root: The folder with `MANIFEST.toml` and the templates; `None` for those of the installed package.

    Returns:
        The findings, in the order of the checks and, inside a check, of the paths; empty when nothing is wrong.

    Raises:
        GuideError: If the folder does not exist, its name is not valid, the templates are broken, or the rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not valid.
    """

    # 1. The folder must exist; its name gives the tokens of the templates
    root = folder.resolve()
    validate_library_folder_exists(root)

    # 2. What the skeleton should hold: the content of every file and its kind (`plan_scaffold` and the manifest list them in the same order)
    plan = plan_scaffold(root.name, date.today().year, templates_root)
    kinds = dict(zip(plan["files"], (entry["kind"] for entry in load_manifest(templates_root)["templates"])))

    import_name = derive_name_tokens(root.name)["IMPORT"]

    # 3. The files of the folder, and the text of those that are text, read once for all the checks
    files = iter_repository_files(root)
    texts = read_repository_texts(root)

    # 4. The files that the author left out of a check, each rule with its reason and the checks it names (`pyproject.toml`)
    rules = read_ignore_rules(texts)

    # 5. The checks, each one function; those that search a text get the texts that the rules left them
    return [
        *check_files_exist(root, plan["files"]),
        *check_files_match_template(root, plan["files"], kinds),
        *check_namespace_has_no_init(root),
        *check_no_tokens_left(apply_ignore_rules(texts, rules, "token-left")),
        *check_no_todo_left(apply_ignore_rules(texts, rules, "todo-left")),
        *check_no_comments_left(apply_ignore_rules(texts, rules, "comment-left")),
        *check_no_placeholders_left(apply_ignore_rules(texts, rules, "placeholder-left")),
        *check_version_agrees(texts),
        *check_python_agrees(texts),
        *check_license_year_agrees(texts),
        *check_typing_agrees(apply_ignore_rules(texts, rules, "typing-differs"), import_name),
        *check_coverage_agrees(apply_ignore_rules(texts, rules, "coverage-differs"), import_name),
        *check_keyword_present(apply_ignore_rules(texts, rules, "keyword-missing"), root.name),
        *check_legend_present(apply_ignore_rules(texts, rules, "legend-missing")),
        *check_dependencies_listed(apply_ignore_rules(texts, rules, "dependency-differs")),
        *check_links_resolve(apply_ignore_rules(texts, rules, "link-broken"), texts, files),
        *find_unused_ignore_rules(texts, rules),
    ]


_DESIGN_NOTES = """
# check_library — All the Checks, One Look at the Folder

## Purpose
Builds what the checks compare with (the skeleton from the templates, the files and the texts of the folder) once, and hands it to
the checks, so that no check reads the disk on its own.

## The Rules of the Author
Each check that searches a text gets the texts without the files that the rules of `pyproject.toml` leave out of that check. A rule without `checks` leaves its files out of the four searches
for something left, and a rule that names `link-broken` leaves its files out of the check of the links. The other checks, and a rule that matches no file (`ignore-unused`), are reported as always.

## The Skeleton of the Year
`plan_scaffold` is given the current year; the checks use only the kinds `copy` and `empty`, which do not depend on it.
The year in `LICENSE` is compared with the CHANGELOG by its own check.
"""

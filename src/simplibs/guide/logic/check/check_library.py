from datetime import date
from pathlib import Path
# Outers
from ..manifest import load_manifest
from ..scaffold import plan_scaffold
# Inners
from ._helpers import read_repository_texts
from ._validations import validate_library_folder_exists
from .Finding import Finding
from .check_files_exist import check_files_exist
from .check_files_match_template import check_files_match_template
from .check_license_year_agrees import check_license_year_agrees
from .check_namespace_has_no_init import check_namespace_has_no_init
from .check_no_comments_left import check_no_comments_left
from .check_no_placeholders_left import check_no_placeholders_left
from .check_no_todo_left import check_no_todo_left
from .check_no_tokens_left import check_no_tokens_left
from .check_python_agrees import check_python_agrees
from .check_version_agrees import check_version_agrees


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
        GuideError: If the folder does not exist, its name is not valid, or the templates are broken.
    """

    # 1. The folder must exist; its name gives the tokens of the templates
    root = folder.resolve()
    validate_library_folder_exists(root)

    # 2. What the skeleton should hold: the content of every file and its kind (`plan_scaffold` and the manifest list them in the same order)
    plan = plan_scaffold(root.name, date.today().year, templates_root)
    kinds = dict(zip(plan["files"], (entry["kind"] for entry in load_manifest(templates_root)["templates"])))

    # 3. The text files of the folder, read once for all the checks
    texts = read_repository_texts(root)

    # 4. The checks, each one function
    return [
        *check_files_exist(root, plan["files"]),
        *check_files_match_template(root, plan["files"], kinds),
        *check_namespace_has_no_init(root),
        *check_no_tokens_left(texts),
        *check_no_todo_left(texts),
        *check_no_comments_left(texts),
        *check_no_placeholders_left(texts),
        *check_version_agrees(texts),
        *check_python_agrees(texts),
        *check_license_year_agrees(texts),
    ]


_DESIGN_NOTES = """
# check_library — All the Checks, One Look at the Folder

## Purpose
Builds what the checks compare with (the skeleton from the templates, the texts of the folder) once, and hands it to
the checks, so that no check reads the disk on its own.

## The Skeleton of the Year
`plan_scaffold` is given the current year; the checks use only the kinds `copy` and `empty`, which do not depend on it.
The year in `LICENSE` is compared with the CHANGELOG by its own check.
"""

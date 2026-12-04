import argparse
from pathlib import Path
# Outers
from ....logic.derive_library_names import derive_name_tokens
from ....logic.scaffold_library import scaffold_library
# Inners
from ._tools import ask_for_confirmation, format_scaffold_report


def run_new_command(
    arguments: argparse.Namespace,
) -> int:
    """Run the command `new`: show the names, ask, make the files and print what was done.

    Args:
        arguments: The parsed arguments: `folder`, `yes`, `dry_run`, `force`.

    Returns:
        0 when the files were made (or listed with `--dry-run`), 1 when the question was answered with no.

    Raises:
        GuideError: If the name of the folder is not valid, the templates are broken, a path clashes with something on the disk, or the disk refuses a write.
    """

    # 1. The names come from the folder; a bad name stops here, before anything is shown or asked
    root = Path(arguments.folder).resolve()
    tokens = derive_name_tokens(root.name)

    # 2. Show what the generator understood
    print(f"Library folder: {root}")
    print(f"  NAME    {tokens['NAME']}")
    print(f"  IMPORT  {tokens['IMPORT']}")
    print(f"  UPPER   {tokens['UPPER']}")

    # 3. Ask, unless the answer is not needed: `--yes` says it, `--dry-run` writes nothing
    if not (arguments.yes or arguments.dry_run):
        question = "Make the files of the library here?"
        if arguments.force:
            # `--force` replaces what exists, so the question names the files: a preview says which ones
            preview = scaffold_library(root, force=True, dry_run=True)
            count = len(preview["overwritten"])
            if count:
                print("These existing files would be overwritten:")
                print(*(f"  {path}" for path in preview["overwritten"]), sep="\n")
                question = f"Overwrite {count} existing file{'' if count == 1 else 's'}?"
        if not ask_for_confirmation(question):
            print("Nothing was written. Use --yes to skip the question.")
            return 1

    # 4. Make the files, or only list them, and print the report
    report = scaffold_library(root, force=arguments.force, dry_run=arguments.dry_run)
    print(*format_scaffold_report(report, dry_run=arguments.dry_run), sep="\n")

    # 5. What to do next, or how to overwrite what was skipped
    if report["skipped"] and not arguments.force:
        print("Files that exist were left as they are; --force overwrites them.")
    if not arguments.dry_run and (report["created"] or report["overwritten"]):
        print("Next: run `simplibs-guide check`; it lists every TODO(simplibs) that is still left.")

    return 0


_DESIGN_NOTES = """
# run_new_command — Show, Ask, Write, Report

## Purpose
Everything the user sees of `new`, in the order they see it. The names come first, so a wrong folder name is
noticed before any question; the question comes next, so nothing is written on a mistake.

## No Logic of Its Own
It calls `derive_name_tokens` to show the names and `scaffold_library` to do the work. Which files exist and what is
in them is decided in `logic/scaffold_library`.

## The Question with `--force`
`--force` replaces every file that exists, in an old library too (README, pyproject, CHANGELOG come back as in the
templates). So without `--yes` a preview (`dry_run=True`, nothing written) lists the files that would be overwritten, and
the question counts them. When nothing would be overwritten, the question is the usual one.
"""

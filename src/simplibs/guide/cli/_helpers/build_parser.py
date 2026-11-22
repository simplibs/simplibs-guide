import argparse
# Inners
from .run_check_command import run_check_command
from .run_create_files_command import run_create_files_command
from .run_new_command import run_new_command
from .run_zip_command import run_zip_command


def build_parser() -> argparse.ArgumentParser:
    """Build the parser of the arguments of `simplibs-guide`.

    Returns:
        The parser; every command sets `handler`, the function that runs it and returns the exit code.
    """

    # 1. The program and its commands; a command is required
    parser = argparse.ArgumentParser(
        prog="simplibs-guide",
        description="Tools for building a library of the simplibs system.",
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="command")

    # 2. `new`: the files of a new library, named by its folder
    new = commands.add_parser(
        "new",
        help="make the files of a new library in a folder",
        description=(
            "Make the files of a new library in a folder. The name of the library is the name of the folder "
            "(simplibs-<name>); existing files are skipped unless --force is given."
        ),
    )
    new.add_argument("folder", nargs="?", default=".", help="the folder of the library (default: the current folder)")
    new.add_argument("-y", "--yes", action="store_true", help="do not ask for confirmation")
    new.add_argument("--dry-run", action="store_true", help="only list what would be made; write nothing")
    new.add_argument("--force", action="store_true", help="overwrite the files that exist")
    new.set_defaults(handler=run_new_command)

    # 3. `check`: what is not ready for the upload; it changes nothing
    check = commands.add_parser(
        "check",
        help="list what is not ready for the upload in a library folder",
        description="Check a library folder against the templates and the facts of the checklist. Nothing is changed.",
    )
    check.add_argument("folder", nargs="?", default=".", help="the folder of the library (default: the current folder)")
    check.set_defaults(handler=run_check_command)

    # 4. `zip`: a folder packed into a zip, without what git leaves out
    zip_command = commands.add_parser(
        "zip",
        help="pack a folder into a zip, without what git leaves out",
        description=(
            "Pack a folder into a zip, without what git leaves out. The paths in the zip start in the folder itself. "
            "The zip is named after the folder and put in the current folder, unless --output says another one."
        ),
    )
    zip_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
    zip_command.add_argument("-o", "--output", help="the zip to write (default: <folder name>.zip in the current folder)")
    zip_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
    zip_command.set_defaults(handler=run_zip_command)

    # 5. `create-files`: the files of a batch, made in a folder
    create_files_command = commands.add_parser(
        "create-files",
        help="make the files of a batch: one text, the files split by lines `# >>> path`",
        description=(
            "Make the files of a batch: one text in which every file starts with a line `# >>> relative/path`. "
            "Files that exist are written again; --dry-run shows which. Without a batch the file "
            "_create_files_batch.txt in the folder is used."
        ),
    )
    create_files_command.add_argument("batch", nargs="?", help="the batch file (default: _create_files_batch.txt in the folder)")
    create_files_command.add_argument("-C", "--folder", default=".", help="the folder the files are made in (default: the current folder)")
    create_files_command.add_argument("--only", action="append", metavar="FOLDER", help="allow only paths that start with this folder; repeat for more")
    create_files_command.add_argument("--dry-run", action="store_true", help="only list what would be created or overwritten; write nothing")
    create_files_command.set_defaults(handler=run_create_files_command)

    return parser


_DESIGN_NOTES = """
# build_parser — One Place for the Look of the Command Line

## Purpose
The names of the commands and of their options are written once here, with their help. A new command adds one
`add_parser` block and one `handler`.

## `handler`
Each command sets `handler` with `set_defaults`, so that `run_cli` needs no list of commands: it calls what the
parser chose.
"""

import argparse
# Inners
from .run_check_command import run_check_command
from .run_create_bare_batch_command import run_create_bare_batch_command
from .run_create_batch_command import run_create_batch_command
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
            "The files are made in the current folder, and a relative path of the batch is taken from there too. "
            "Files that exist are written again; --dry-run shows which."
        ),
    )
    create_files_command.add_argument("batch", help="the batch file")
    create_files_command.add_argument("-C", "--folder", default=".", help="the folder the files are made in (default: the current folder); the batch is still taken from the current folder")
    create_files_command.add_argument("--only", action="append", metavar="FOLDER", help="allow only paths that start with this folder; repeat for more")
    create_files_command.add_argument("--dry-run", action="store_true", help="only list what would be created or overwritten; write nothing")
    create_files_command.set_defaults(handler=run_create_files_command)

    # 6. `create-batch`: the text files of a folder, packed into one batch (the reverse of `create-files`)
    create_batch_command = commands.add_parser(
        "create-batch",
        help="pack the text files of a folder into one batch: the reverse of `create-files`",
        description=(
            "Pack the text files of a folder into one batch: every file under a line `# >>> relative/path`, without what git leaves out. "
            "Files that are not UTF-8 text, or that have a line starting with the marker, are left out and listed. "
            "The batch is named <folder name>_batch.txt and put in the current folder, unless --output says another one."
        ),
    )
    create_batch_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
    create_batch_command.add_argument("-o", "--output", help="the batch to write (default: <folder name>_batch.txt in the current folder)")
    create_batch_command.add_argument("--max-depth", type=int, metavar="N", help="pack only files at most N folders deep (0: the files of the folder itself; default: any depth)")
    create_batch_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
    create_batch_command.set_defaults(handler=run_create_batch_command)

    # 7. `create-bare-batch`: the Python code of a folder without its words, in one batch (lossy, to read)
    create_bare_batch_command = commands.add_parser(
        "create-bare-batch",
        help="pack the Python code of a folder into one batch, without comments, docstrings and design notes",
        description=(
            "Pack the .py files of a folder into one batch, each under a line `# >>> relative/path`, without comment lines, docstrings and the block _DESIGN_NOTES. "
            "The text is for reading (for example by an AI), not for making files from. Files that cannot be parsed are left out and listed. "
            "The batch is named <folder name>_bare_batch.txt and put in the current folder, unless --output says another one."
        ),
    )
    create_bare_batch_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
    create_bare_batch_command.add_argument("-o", "--output", help="the batch to write (default: <folder name>_bare_batch.txt in the current folder)")
    create_bare_batch_command.add_argument("--max-depth", type=int, metavar="N", help="pack only files at most N folders deep (0: the files of the folder itself; default: any depth)")
    create_bare_batch_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
    create_bare_batch_command.set_defaults(handler=run_create_bare_batch_command)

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

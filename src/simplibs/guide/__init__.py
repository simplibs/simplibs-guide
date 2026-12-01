# Inners
from .exceptions import GuideError
from .logic.archive_library import ArchiveReport, archive_folder
from .logic.check_library import Finding, check_library
from .logic.derive_library_names import derive_name_tokens
from .logic.pack_and_unpack_batches import BatchBuildReport, BatchReport, create_bare_batch, create_batch, create_files, plan_batch, write_batch
from .logic.scaffold_library import ScaffoldPlan, ScaffoldReport, plan_scaffold, scaffold_library, write_scaffold

__all__ = [
    # scaffold: make the files of a new library
    "plan_scaffold",
    "scaffold_library",
    "write_scaffold",
    "ScaffoldPlan",
    "ScaffoldReport",
    # check: list what is not ready for the upload
    "check_library",
    "Finding",
    # archive: pack a folder into a zip
    "archive_folder",
    "ArchiveReport",
    # batch: make the files of a batch (many files in one text), and pack a folder into one
    "plan_batch",
    "write_batch",
    "create_files",
    "BatchReport",
    "create_batch",
    "create_bare_batch",
    "BatchBuildReport",
    # names: the shapes of the name of a library
    "derive_name_tokens",
    # exceptions: the one error of the library
    "GuideError",
]


_DESIGN_NOTES = """
# simplibs-guide — Package Root

## Purpose
The guides, the templates and the tools for building a library of the simplibs system: make the files of a new library
from the templates, and check a library folder before the upload. Everything is also a command, `simplibs-guide`.

## Internal Components Registry

| Component      | Type    | Description                                                                         |
| :------------- | :------ | :---------------------------------------------------------------------------------- |
| `exceptions`   | Folder  | `GuideError`, the one error of the library.                                         |
| `logic`        | Folder  | What the tools do: the names, the manifest, the scaffold, check, zip and batch.            |
| `cli`          | Folder  | The command line: `new`, `check`, `zip`, `create-files`, `create-batch`, `create-bare-batch`; the entry point `run_cli` is in here.   |
| `templates`    | Folder  | The data: `MANIFEST.toml` and the templates that the generator and the check read.  |
| `__main__.py`  | File    | `python -m simplibs.guide`, the same command as `simplibs-guide`.                   |
| `py.typed`     | File    | The marker that the package has type annotations.                                   |

## What the Root Exports
The functions that make and check a library, and the types that appear in their signatures:

    from simplibs.guide import check_library, scaffold_library, GuideError

## What the Root Deliberately Does NOT Export
* **`cli/`**: the command line is started by the command, not imported; its entry point is `simplibs.guide.cli:run_cli`.
* **`load_manifest`, `find_templates_root` and `Manifest`**: the manifest is the file of the tools themselves; a caller
  has no use for it, and a name that is not public can be changed without a new major version.
* **`MANUAL_CHECKS`**: the list of the points a person checks by hand is printed by the command and is not a function of the library.

## `__all__`
Defined here only. The sub-packages have plain re-imports.

## Level 00
The library stands before `simplibs-exception` and has no dependency, so `GuideError` is its own plain error and not
a card of the exception library. The rest of the rules of the guide holds.
"""

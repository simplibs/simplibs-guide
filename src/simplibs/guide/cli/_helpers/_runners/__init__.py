from .run_check_command import run_check_command
from .run_create_bare_batch_command import run_create_bare_batch_command
from .run_create_batch_command import run_create_batch_command
from .run_create_files_command import run_create_files_command
from .run_new_command import run_new_command
from .run_zip_command import run_zip_command


_DESIGN_NOTES = """
# Runners Sub-Package

## Purpose
The commands, one file each; `run_cli` calls them. Nothing here leaves the library.

## Internal Components Registry

| Component                       | Type     | Description                                                                                                      |
| :------------------------------ | :------- | :--------------------------------------------------------------------------------------------------------------- |
| `run_check_command`             | Function | Run the command `check`: check a library folder and print what is not ready, then what only a person can answer. |
| `run_create_bare_batch_command` | Function | Run the command `create-bare-batch`: pack the Python code of a folder into one batch and print what was packed.  |
| `run_create_batch_command`      | Function | Run the command `create-batch`: pack a folder into one batch and print what was packed.                          |
| `run_create_files_command`      | Function | Run the command `create-files`: make the files of a batch and print what was made.                               |
| `run_new_command`               | Function | Run the command `new`: show the names, ask, make the files and print what was done.                              |
| `run_zip_command`               | Function | Run the command `zip`: pack a folder into a zip and print what was packed.                                       |
| `_tools`                        | Folder   | The small steps used here; not exported.                                                                         |
"""

from .ask_for_confirmation import ask_for_confirmation
from .build_parser import build_parser
from .format_archive_report import format_archive_report
from .format_batch_report import format_batch_report
from .format_findings import format_findings
from .format_scaffold_report import format_scaffold_report
from .run_check_command import run_check_command
from .run_create_files_command import run_create_files_command
from .run_new_command import run_new_command
from .run_zip_command import run_zip_command


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The parts of the command line. Nothing here leaves the library.

## Internal Components Registry

| Component                | Type     | Description                                                             |
| :----------------------- | :------- | :---------------------------------------------------------------------- |
| `build_parser`           | Function | The parser of the arguments and its commands.                           |
| `run_new_command`        | Function | The command `new`: show the names, ask, make the files, print the report. |
| `run_check_command`      | Function | The command `check`: check a folder, print the findings and the points for the hand. |
| `format_findings`        | Function | The findings of a check as lines of text.                               |
| `ask_for_confirmation`   | Function | One yes or no question; no answer (no terminal) is a no.                |
| `format_scaffold_report` | Function | The report of the writing as lines of text.                             |
| `run_zip_command`        | Function | The command `zip`: pack a folder into a zip, print what was packed.     |
| `format_archive_report`  | Function | The report of the packing as lines of text.                             |
| `run_create_files_command` | Function | The command `create-files`: make the files of a batch, print what was made. |
| `format_batch_report`    | Function | The report of a batch as lines of text.                                 |
"""

from .ask_for_confirmation import ask_for_confirmation
from .format_archive_report import format_archive_report
from .format_batch_build_report import format_batch_build_report
from .format_batch_report import format_batch_report
from .format_findings import format_findings
from .format_scaffold_report import format_scaffold_report


_DESIGN_NOTES = """
# Tools Sub-Package

## Purpose
The small steps that the code next to this folder calls. Nothing here leaves the library.

## Internal Components Registry

| Component                   | Type     | Description                                                   |
| :-------------------------- | :------- | :------------------------------------------------------------ |
| `ask_for_confirmation`      | Function | Ask one yes or no question on the terminal.                   |
| `format_archive_report`     | Function | Turn the report of a packing into lines of text.              |
| `format_batch_build_report` | Function | Turn the report of a packing into a batch into lines of text. |
| `format_batch_report`       | Function | Turn the report of a batch into lines of text.                |
| `format_findings`           | Function | Turn the findings of a check into lines of text.              |
| `format_scaffold_report`    | Function | Turn the report of the writing into lines of text.            |
"""

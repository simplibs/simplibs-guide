from .parse_batch_path import parse_batch_path
from .split_batch import split_batch


_DESIGN_NOTES = """
# Plan Batch Sub-Package

## Purpose
The parts of `plan_batch`, which only it uses. Nothing here leaves the library.

## Internal Components Registry

| Component          | Type     | Description                                              |
| :----------------- | :------- | :------------------------------------------------------- |
| `parse_batch_path` | Function | Turn the text after a marker into a clean relative path. |
| `split_batch`      | Function | Cut the text of a batch into its blocks.                 |
| `_validations`     | Folder   | The checks and the errors they raise; not exported.      |
"""

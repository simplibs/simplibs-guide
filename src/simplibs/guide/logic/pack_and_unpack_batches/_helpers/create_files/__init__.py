from .read_batch_text import read_batch_text


_DESIGN_NOTES = """
# Create Files Sub-Package

## Purpose
The parts of `create_files`, which only it uses. Nothing here leaves the library.

## Internal Components Registry

| Component         | Type     | Description                                         |
| :---------------- | :------- | :-------------------------------------------------- |
| `read_batch_text` | Function | Read the text of a batch file.                      |
| `_validations`    | Folder   | The checks and the errors they raise; not exported. |
"""

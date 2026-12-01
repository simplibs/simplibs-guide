from .build_file_content import build_file_content
from .fill_tokens import fill_tokens
from .read_about_text import read_about_text


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
What the code next to this folder uses, sorted by who uses it. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                                                      |
| :------------------- | :------- | :--------------------------------------------------------------- |
| `build_file_content` | Function | Build the content of one file by the kind of its manifest entry. |
| `fill_tokens`        | Function | Put the values in place of the tokens of a text.                 |
| `read_about_text`    | Function | Read the template whose content is the token `ABOUT`.            |
| `_constants`         | Folder   | The fixed values used here; not exported.                        |
| `_validations`       | Folder   | The checks and the errors they raise; not exported.              |
"""

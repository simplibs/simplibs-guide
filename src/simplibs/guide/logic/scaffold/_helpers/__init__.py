from .ABOUT_SOURCE import ABOUT_SOURCE
from .TOKEN_PATTERN import TOKEN_PATTERN
from .build_file_content import build_file_content
from .fill_tokens import fill_tokens
from .read_about_text import read_about_text


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The pieces of one file of the plan: the tokens, and the content by its kind. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                                                          |
| :------------------- | :------- | :------------------------------------------------------------------- |
| `ABOUT_SOURCE`       | Constant | The template whose whole text is the token `ABOUT`.                  |
| `TOKEN_PATTERN`      | Constant | The shape of a token: capitals between two `@@`.                     |
| `read_about_text`    | Function | The text of the about template.                                      |
| `fill_tokens`        | Function | Puts the values in place of the tokens of a text, in one pass.       |
| `build_file_content` | Function | The content of one file by its kind: copy, tokens, fill, empty.      |
"""

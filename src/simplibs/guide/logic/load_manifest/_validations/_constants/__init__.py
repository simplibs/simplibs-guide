from .TEMPLATE_KINDS import TEMPLATE_KINDS


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component        | Type     | Description                                                                                                                                                       |
| :--------------- | :------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `TEMPLATE_KINDS` | Constant | The kinds of an entry: `copy` (byte for byte), `tokens` (tokens filled in), `fill` (tokens filled in, `TODO(simplibs)` left), `empty` (an empty file, no source). |
"""

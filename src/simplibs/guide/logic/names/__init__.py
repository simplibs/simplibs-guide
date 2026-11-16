from .derive_name_tokens import derive_name_tokens


_DESIGN_NOTES = """
# Names Sub-Package

## Purpose
The name of a library in its three shapes: from the folder `simplibs-extractor-html` to `NAME`, `IMPORT` and `UPPER`.

## Internal Components Registry

| Component           | Type     | Description                                                              |
| :------------------ | :------- | :----------------------------------------------------------------------- |
| `derive_name_tokens` | Function | Turns the name of a library folder into the tokens `NAME`, `IMPORT`, `UPPER`. |
| `_helpers`          | Folder   | The prefix and the pattern of the name; not exported.                    |
| `_validations`      | Folder   | The checks of the name and the errors they raise; not exported.          |

## Layering & Design
- The rules of the name are written in the structure guide (chapter 2, *The rules of the name*); this folder only applies them.
"""

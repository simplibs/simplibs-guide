from .read_manifest_file import read_manifest_file


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
What the code next to this folder uses, sorted by who uses it. Nothing here leaves the library.

## Internal Components Registry

| Component            | Type     | Description                                         |
| :------------------- | :------- | :-------------------------------------------------- |
| `read_manifest_file` | Function | Read the manifest file as TOML.                     |
| `_validations`       | Folder   | The checks and the errors they raise; not exported. |
"""

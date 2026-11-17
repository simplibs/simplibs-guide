from .PENDING_STATUS import PENDING_STATUS
from .TEMPLATE_KINDS import TEMPLATE_KINDS
from .read_manifest_file import read_manifest_file


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The constants of the manifest and the reading of its file. Nothing here leaves the library.

## Internal Components Registry

| Component           | Type     | Description                                                       |
| :------------------ | :------- | :---------------------------------------------------------------- |
| `PENDING_STATUS`    | Constant | The only value of `status`: the template is not written yet.      |
| `TEMPLATE_KINDS`    | Constant | The kinds of an entry: `copy`, `tokens`, `fill`, `empty`.         |
| `read_manifest_file` | Function | Reads the TOML file; a missing or unreadable file is an error.   |
"""

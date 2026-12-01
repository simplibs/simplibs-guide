from .types import Manifest
from .find_templates_root import find_templates_root
from .load_manifest import load_manifest


_DESIGN_NOTES = """
# Manifest Sub-Package

## Purpose
Reads `MANIFEST.toml` from the templates that lie in the package and gives the generator its list: which template
becomes which file, which folders to make and which tokens exist.

## Internal Components Registry

| Component             | Type     | Description                                                                        |
| :-------------------- | :------- | :--------------------------------------------------------------------------------- |
| `Manifest`            | Type     | The shape of what `load_manifest` returns: the tokens, the templates, the folders. |
| `find_templates_root` | Function | The folder `templates/` of the installed package.                                  |
| `load_manifest`       | Function | Reads and checks the manifest; the entries with `status = "pending"` are left out. |
| `_constants`          | Folder   | The fixed values used here; not exported.                                          |
| `_helpers`            | Folder   | What the files here use, sorted by who uses it; not exported.                      |
| `_validations`        | Folder   | The checks and the errors they raise; not exported.                                |
| `types`               | Folder   | The types that leave the domain.                                                   |

## Layering & Design
- The rules of the manifest (kinds, tokens, `status`, `[[folder]]`) are written at the top of `MANIFEST.toml` itself and in the structure guide; this folder only applies them.
"""

_DESIGN_NOTES = """
# Templates — Data of the Tools

## Purpose
The files that the generator copies and fills in and that the check compares with. It is a package only so that the
wheel carries it and `importlib.resources` finds it after `pip install`; no code runs from it.

## Internal Components Registry

| Component       | Type   | Description                                                                              |
| :-------------- | :----- | :--------------------------------------------------------------------------------------- |
| `MANIFEST.toml` | File   | The list of what a new library is made of: the tokens, the templates (source, target, kind) and the folders. |
| `files/`        | Folder | The templates of the files of a library (`pyproject.toml.tmpl`, `.gitignore.tmpl`, …).   |
| `scripts/`      | Folder | The templates of the working scripts (`create_files.py.tmpl`, `create_files_batch.txt.tmpl`, `create_code_zip.py.tmpl`, `fix_line_endings.py.tmpl`, `create_batch.py.tmpl`, `create_bare_batch.py.tmpl`). |

## Layering & Design
- The rules of the manifest are written at the top of `MANIFEST.toml`; the templates themselves explain their tokens.
- `package-data` in `pyproject.toml` lists `templates/**/*` and `templates/**/.*` (the second one for the files that begin with a dot).
"""

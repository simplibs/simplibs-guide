_DESIGN_NOTES = """
# Logic Sub-Package

## Purpose
What the tools do, apart from the command line: the commands only read the arguments, call these domains and print.
The root imports the public names from them directly (`simplibs.guide.logic.scaffold`, …).

## Internal Components Registry

| Component  | Type   | Description                                                                          |
| :--------- | :----- | :----------------------------------------------------------------------------------- |
| `names`    | Folder | The three shapes of a library name, `NAME`, `IMPORT` and `UPPER`, from the folder name. |
| `manifest` | Folder | Reads and checks `MANIFEST.toml`: the tokens, the templates, the folders.            |
| `scaffold` | Folder | Plans and writes the files of a new library from the templates.                      |
| `check`    | Folder | Lists what is not ready for the upload in a library folder.                          |
| `archive`  | Folder | Packs a folder into a zip, without what git leaves out.                              |
| `batch`    | Folder | Makes the files of a batch (many files in one text, split by marker lines), and packs a folder into one, whole or as bare code for an AI. |

## Layering & Design
- `names`, `manifest` and `archive` stand on their own; `batch` uses the walk of `archive` (its public `collect_archive_files`) to pack files; `scaffold` uses the first two; `check` uses `scaffold` to know what the skeleton should hold.
- A domain never imports the `_helpers` or `_validations` of another one.
"""

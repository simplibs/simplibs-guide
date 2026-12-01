_DESIGN_NOTES = """
# Logic Sub-Package

## Purpose
What the tools do, apart from the command line: the commands only read the arguments, call these domains and print.
The root imports the public names from them directly (`simplibs.guide.logic.scaffold_library`, …).

## Internal Components Registry

| Component                 | Type   | Description                                                                                                                               |
| :------------------------ | :----- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| `derive_library_names`    | Folder | The three shapes of a library name, `NAME`, `IMPORT` and `UPPER`, from the folder name.                                                   |
| `load_manifest`           | Folder | Reads and checks `MANIFEST.toml`: the tokens, the templates, the folders.                                                                 |
| `scaffold_library`        | Folder | Plans and writes the files of a new library from the templates.                                                                           |
| `check_library`           | Folder | Lists what is not ready for the upload in a library folder.                                                                               |
| `archive_library`         | Folder | Packs a folder into a zip, without what git leaves out.                                                                                   |
| `pack_and_unpack_batches` | Folder | Makes the files of a batch (many files in one text, split by marker lines), and packs a folder into one, whole or as bare code for an AI. |

## Layering & Design
- `derive_library_names`, `load_manifest` and `archive_library` stand on their own; `pack_and_unpack_batches` uses the walk of `archive_library` (its public `collect_archive_files`) to pack files; `scaffold_library` uses the first two; `check_library` uses `scaffold_library` to know what the skeleton should hold.
- A domain never imports the `_helpers` or `_validations` of another one.
"""

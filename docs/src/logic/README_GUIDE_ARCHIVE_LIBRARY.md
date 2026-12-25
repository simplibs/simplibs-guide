# 📦 `guide/logic/archive_library` — Pack a Folder Into a Zip

**A folder in, one zip out — without what git leaves out.**

The `archive_library` package packs a library folder into a zip that can be handed over (to an assistant, to a backup)
without the history, the caches, the build and the author's drawer. It is the same work as the script
`_create_code_zip.py` of a library, and the command [`simplibs-guide zip`](../README_GUIDE_CLI.md) runs it. The package holds
one function, the walk that collects the files (the command `create-batch` packs with it too), and the type of its answer.

```python
from pathlib import Path
from simplibs.guide import archive_folder

archive_folder(Path("simplibs-text"), dry_run=True)["files"]
# -> ['README.md', 'src/simplibs/text/__init__.py', 'tests/test_a.py']
```

The examples below use a folder `simplibs-text` that holds `README.md`, `src/simplibs/text/__init__.py`,
`tests/test_a.py` and, besides them, `.git/`, `__DOC__/`, `dist/` and `_create_files.py`.

## A note on what is left out

The zip leaves out what `.gitignore` leaves out, and `.git` too, because a zip that is handed over must not carry
the history. The lists are in [What a zip leaves out](#what-a-zip-leaves-out). The same lists stand in the script
`_create_code_zip.py` of a library; the script is one file with no import, so the package writes them out again.
They stand also in the check and in `.gitignore`, and a test keeps them all equal. *When one list changes, the others change with it.*

## A note on the preview

`dry_run=True` returns the same list of files as the real run: the writing starts only after the list is made, so
the preview cannot differ from what the zip would hold.

---

## 🧭 Table of Contents

* [`archive_folder`](#archive_folder)
* [`ArchiveReport`](#archivereport)
* [`collect_archive_files`](#collect_archive_files)
* [What a zip leaves out](#what-a-zip-leaves-out)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#️-logicarchive_library--pack-a-folder)

---

### `archive_folder`

Packs a folder into a zip, or — with `dry_run` — only lists what would be packed.

**Parameters:**
* `folder` (*Path*): The folder to pack. The paths in the zip start in this folder itself, not in its parent.
* `output` (*Path | None*, keyword-only, default `None`): The zip to write. `None` means `<folder name>.zip` in the
  **current folder**.
* `dry_run` (*bool*, keyword-only, default `False`): `True` lists the files and writes nothing.

**Returns:**
* `ArchiveReport`: The folder, the zip, the packed paths, whether the zip was written and its size.

**Raises:**
* `GuideError` (`GUIDE_ARCHIVE_FOLDER_MISSING_ERROR`): The folder does not exist or is not a folder.
* `GuideError` (`GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR`): The zip to write is the path of a folder.

**Example usage:**
```python
report = archive_folder(Path("simplibs-text"), dry_run=True)
report["written"]                                                       # -> False
archive_folder(Path("simplibs-text"), output=Path("out/text.zip"))["written"]
# -> True
archive_folder(Path("nope"))                                            # -> raises: the folder does not exist
archive_folder(Path("simplibs-text"), output=Path("simplibs-text/tests"))
# -> raises: the zip to write is the path of a folder
```

**Why the zip is never packed into itself.** A zip that lies inside the folder is left out twice over: `*.zip` is
left out by name, and the path of the zip is compared too, so a zip with another name is left out as well.

**Why the current folder.** The place a person stands in when typing the command is the place they look for the
result; `output` names another one.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The folder must exist
folder = folder.resolve()
validate_archive_folder_exists(folder)

# 2. The zip: given, or named after the folder and put in the current folder
zip_path = (output if output is not None else Path.cwd() / f"{folder.name}.zip").resolve()
validate_archive_output(zip_path)

# 3. The files, without the zip itself when it lies inside the folder
files = [path for path in collect_archive_files(folder) if (folder / path).resolve() != zip_path]
paths = [path.as_posix() for path in files]

# 4. A preview writes nothing
if dry_run:
    return {"folder": str(folder), "output": str(zip_path), "files": paths, "written": False, "size_kb": 0}

# 5. Write the zip
zip_path.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
    for path in files:
        archive.write(folder / path, path.as_posix())

return {"folder": str(folder), "output": str(zip_path), "files": paths, "written": True, "size_kb": (zip_path.stat().st_size + 1023) // 1024}
```

</details>

> 💡 A zip of the same name is **written again**, without a question, as the script of a library does. `size_kb`
> rounds up, so a zip that was written never shows `0`.

[▲ Back to top](#-table-of-contents)

---

### `ArchiveReport`

The answer of `archive_folder`: what is in the zip. A `TypedDict`, so it is a plain `dict` at run time.

| Attribute | Type | Description |
|---|---|---|
| `folder` | `str` | The folder that was packed. |
| `output` | `str` | The zip that was written, or would be written with `dry_run`. |
| `files` | `list[str]` | The paths in the zip, relative to the folder, with `/` as the separator, in the order they are packed. |
| `written` | `bool` | Whether the zip was written; `False` with `dry_run`. |
| `size_kb` | `int` | The size of the zip in kilobytes, rounded up; `0` when it was not written. |

**Under the hood:**
```python
class ArchiveReport(TypedDict):
    folder: str
    output: str
    files: list[str]
    written: bool
    size_kb: int
```

[▲ Back to top](#-table-of-contents)

---

### `collect_archive_files`

Lists the files of a folder that a zip would hold. It is the walk of `archive_folder`, and the command `create-batch` packs the same
files, so the lists of what is left out stay in one place. The package `logic/archive_library` exports it; the root of the library does not.

**Parameters:**
* `folder` (*Path*): The folder to walk.

**Returns:**
* `list[Path]`: The files, relative to the folder, in a fixed order: folders and files are sorted by name at every level.

**Raises:** nothing. It does not check the folder; `archive_folder` and `create_batch` do that before they call it.

**Example usage:**
```python
from pathlib import Path
from simplibs.guide.logic.archive import collect_archive_files

[path.as_posix() for path in collect_archive_files(Path("simplibs-text"))]
# -> ['README.md', 'src/simplibs/text/__init__.py', 'tests/test_a.py']
```

[▲ Back to top](#-table-of-contents)

---

### What a zip leaves out

Six lists, in two groups: what is left out **everywhere**, and what is left out **only in the root** of the packed
folder.

| List | Where | What is in it |
|---|---|---|
| Folders by name | at any depth | `.git`, `.venv`, `venv`, `_old`, `__pycache__`, `.idea`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `htmlcov`, `node_modules` |
| Folders by pattern | at any depth | `*.egg-info` |
| Files by pattern | in every folder | `*.pyc`, `*.pyo`, `*.pyd`, `*.zip`, `*.whl`, `.coverage`, `.coverage.*`, `.DS_Store`, `Thumbs.db`, `.env` |
| Folders by name | the root only | `dist`, `build`, `__DOC__` |
| Files by name | the root only | `_create_files.py`, `_create_files_test.txt`, `_create_code_zip.py`, `_fix_line_endings.py`, `_create_batch.py`, `_create_bare_batch.py` |
| Files by pattern | the root only | `*_batch.txt` |

**Why some count only in the root.** A name with a leading slash in `.gitignore` (`/dist/`, `/build/`, `/__DOC__/`,
`/_create_files.py` and the other tools, `/*_batch.txt`) means the root only. The same name deeper in the tree is a part of the
library and is packed: a package `src/simplibs/<IMPORT>/build/` stays in the zip.

**Whole names, one pattern.** The tools of `__DOC__/_tools/` are named in full, so a file of the library that only starts like
one of them is packed. The one pattern, `*_batch.txt`, is for the batches that `create-batch` and `create-bare-batch` write: their
name carries the name of the folder, and they hold the whole code, so they must not travel in a zip.

**`_old` is an exact name.** It is the folder where the author keeps a copy while working; older copies lie inside it. A prefix such
as `_old*` could leave a real folder out of the zip without a word, while a forgotten `_old2` is found by the checks.

**The order.** Folders and files are sorted by name at every level, so two zips of the same folder hold the same
paths in the same order.

**Under the hood:**
```python
# 1. Walk the folder; the left-out folders are dropped from the walk, so they are never entered (a few only in the root, which is the folder itself)
files: list[Path] = []
for current, subfolders, names in os.walk(folder):
    subfolders[:] = sorted(name for name in subfolders if not is_excluded_folder(name, Path(current) == folder))

    # 2. The files of this folder, in order, without those that are left out
    for name in sorted(names):
        relative = (Path(current) / name).relative_to(folder)
        if not is_excluded_file(relative):
            files.append(relative)

return files
```

The two questions it asks. `is_excluded_folder(name, in_root)`:

```python
# 1. By name in every folder, by name in the root only, then by pattern; the case of the pattern counts on every system
return (
    name in EXCLUDED_FOLDERS
    or (in_root and name in EXCLUDED_ROOT_FOLDERS)
    or any(fnmatch.fnmatchcase(name, pattern) for pattern in EXCLUDED_FOLDER_PATTERNS)
)
```

and `is_excluded_file(relative)`:

```python
# 1. The root has its own names (whole names) and its own patterns, and they count only for a file in the root
in_root = len(relative.parts) == 1
if in_root and relative.name in EXCLUDED_ROOT_FILES:
    return True

# 2. The patterns of every folder, and those of the root when the file lies in the root
patterns = EXCLUDED_FILE_PATTERNS + (EXCLUDED_ROOT_FILE_PATTERNS if in_root else ())

return any(fnmatch.fnmatchcase(relative.name, pattern) for pattern in patterns)
```

> 💡 `is_excluded_folder` has no default for `in_root`: a default would let a caller forget to say it, and the zip
> would drop a package of the library, or keep a build folder, without a word.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](../README_GUIDE_EXCEPTIONS.md); the name starts with `GUIDE_`. Both are raised before anything is
read or written, so nothing is left half done.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_ARCHIVE_FOLDER_MISSING_ERROR` | `archive_folder` | the folder to pack does not exist or is not a folder |
| `GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR` | `archive_folder` | the path of the zip to write is a folder that exists |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#️-logicarchive_library--pack-a-folder)

# 🏗️ `guide/logic/scaffold_library` — Make the Files of a New Library

**A folder named `simplibs-<name>` in, the skeleton of a library out — planned in memory, written after.**

The `scaffold_library` package makes the files that every new library starts with: the project files, the front page, the
root of the code, two tests and the working files. It reads the templates and `MANIFEST.toml` that lie in the
package, fills in the name and the year, and writes the result. The command
[`simplibs-guide new`](../README_GUIDE_CLI.md) runs it. The package holds three functions and two types.

```python
from pathlib import Path
from simplibs.guide import scaffold_library

scaffold_library(Path("simplibs-text"), year=2026)["folders"]
# -> ['docs', '__DOC__/_tools']
```

The name of the library is **always the name of its folder** ([`derive_name_tokens`](README_GUIDE_DERIVE_LIBRARY_NAMES.md)), so
the folder has to be named `simplibs-<name>` before the call.

| You want to … | Use |
|---|---|
| build everything a library will get, writing nothing | `plan_scaffold` |
| write a plan into a folder, or only see what would happen | `write_scaffold` |
| do both for the folder of a library, as the command does | `scaffold_library` |

## A note on the order: the plan first

`plan_scaffold` checks the name, then the manifest, then fills in **every** template. Only when all of it works does
a plan exist, so the writing cannot fail halfway for a reason that was known beforehand. The two steps are
exported separately so that a command can show the plan, or ask, between them.

## A note on files that exist

An author's file is never overwritten by accident: a file that exists is **skipped** and named in `skipped`.
`force` is the one switch that changes it, and then every overwritten path is named in `overwritten`. A *folder*
where a file belongs (or the other way round) is refused in both cases.

## A note on the tokens

The values come from one place: `NAME`, `IMPORT` and `UPPER` from the folder name, `YEAR` from the caller, `ABOUT`
from one template. The list is **closed**: a token is capital letters between two `@@`, and one that is not on the
list is an error, never text left in a file (a misspelled token would otherwise reach a library unnoticed). The
values are filled in one pass, so the text of `ABOUT` is never searched for tokens again.

`MANIFEST.toml` lists the same five names in its `[tokens]` section, as a help for the reader of the manifest. The
generator does not read that list: the values are set in `plan_scaffold`, and a test keeps the list equal to the five
tokens that exist.

---

## 🧭 Table of Contents

* [`plan_scaffold`](#plan_scaffold)
* [`write_scaffold`](#write_scaffold)
* [`scaffold_library`](#scaffold_library)
* [`ScaffoldPlan`](#scaffoldplan)
* [`ScaffoldReport`](#scaffoldreport)
* [What a new library gets](#what-a-new-library-gets)
* [How a file is made](#how-a-file-is-made)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#-logicscaffold_library--make-a-new-library)

---

### `plan_scaffold`

Builds the plan of a new library: its folders and the content of its files, with the tokens filled in, not yet
written.

**Parameters:**
* `folder_name` (*str*): The name of the library folder, `simplibs-<name>`.
* `year` (*int*): The year for the token `YEAR` (the licence).
* `templates_root` (*Path | None*, default `None`): The folder with `MANIFEST.toml` and the templates. `None`
  means those of the installed package.

**Returns:**
* `ScaffoldPlan`: The folders, and the files with their whole content.

**Raises:**
* `GuideError`: A name that is not valid ([`derive_name_tokens`](README_GUIDE_DERIVE_LIBRARY_NAMES.md#errors-of-this-package)); a
  broken manifest or a missing template (the manifest errors in [the table of all errors](../README_GUIDE_EXCEPTIONS.md#all-the-errors-of-the-library));
  `GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR` or `GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR` ([below](#errors-of-this-package)).

**Example usage:**
```python
plan = plan_scaffold("simplibs-text", 2026)
plan["folders"]                                      # -> ['docs', '__DOC__/_tools']
list(plan["files"])[:3]                              # -> ['.gitignore', '.gitattributes', 'LICENSE']
plan["files"]["src/simplibs/text/py.typed"]          # -> b''
plan_scaffold("text", 2026)                          # -> raises: the prefix `simplibs-` is missing
```

**Under the hood:**
```python
# 1. Where the templates are
root = templates_root if templates_root is not None else find_templates_root()

# 2. The tokens: the three shapes of the name, the year and the text of the about section
tokens = {**derive_name_tokens(folder_name), "YEAR": str(year), "ABOUT": read_about_text(root)}

# 3. The manifest, already checked
manifest = load_manifest(root)

# 4. The folders and the files, with the tokens filled in the targets as well
folders = [fill_tokens(target, tokens, f"the folder {target!r}") for target in manifest["folders"]]
files = {
    fill_tokens(entry["target"], tokens, f"the target {entry['target']!r}"): build_file_content(entry, root, tokens)
    for entry in manifest["templates"]
}

return {"folders": folders, "files": files}
```

> 💡 The tokens are filled in the **targets** too: the path `src/simplibs/<IMPORT>/__init__.py` becomes
> `src/simplibs/text/__init__.py` in the plan.

[▲ Back to top](#-table-of-contents)

---

### `write_scaffold`

Writes a plan into a folder — the only place of the package that touches the disk.

**Parameters:**
* `root` (*Path*): The folder of the library; it is made if it does not exist.
* `plan` (*ScaffoldPlan*): The folders and the files to write.
* `force` (*bool*, keyword-only, default `False`): Overwrite the files that exist; without it they are skipped.
* `dry_run` (*bool*, keyword-only, default `False`): Write nothing, only report what would happen.

**Returns:**
* `ScaffoldReport`: What was made, overwritten and skipped.

**Raises:**
* `GuideError` (`GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR`): A path of the plan clashes with something on the disk: a file where
  a folder belongs, or a folder where a file belongs. Nothing is written.
* `GuideError` (`GUIDE_SCAFFOLD_WRITE_FAILED_ERROR`): The disk refuses a write.

**Example usage:**
```python
plan = plan_scaffold("simplibs-text", 2026)
write_scaffold(Path("simplibs-text"), plan, dry_run=True)["created"][:2]
# -> ['.gitignore', '.gitattributes']
len(write_scaffold(Path("simplibs-text"), plan)["created"])                    # -> 17
len(write_scaffold(Path("simplibs-text"), plan)["skipped"])                    # -> 17
len(write_scaffold(Path("simplibs-text"), plan, force=True)["overwritten"])    # -> 17
Path("simplibs-y").mkdir()
Path("simplibs-y/docs").write_text("a file where the folder belongs")
write_scaffold(Path("simplibs-y"), plan)                                       # -> raises: `docs` is a file, a folder is needed
```

**Why the report is built by the same loop for both runs.** With `dry_run` the report is the same as without it, so
the preview cannot show something the real run would not do.

**Why bytes.** `write_bytes` writes the content as it is, so the line ends of the templates (LF) survive on
Windows too.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. Nothing is written when a path clashes
validate_no_target_conflicts(root, plan)

report: ScaffoldReport = {"folders": [], "created": [], "overwritten": [], "skipped": []}

try:
    # 2. The folders that no file would make
    for folder in plan["folders"]:
        if not (root / folder).is_dir():
            report["folders"].append(folder)
            if not dry_run:
                (root / folder).mkdir(parents=True, exist_ok=True)

    # 3. The files: an existing one is skipped, unless `force` says to overwrite it
    for target, content in plan["files"].items():
        path = root / target
        if path.exists():
            if not force:
                report["skipped"].append(target)
                continue
            report["overwritten"].append(target)
        else:
            report["created"].append(target)
        if not dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
except OSError as error:
    # 4. The disk refused: a message with the way out, not a traceback
    raise_write_failed_error(str(error.filename or root), error.strerror or str(error))

return report
```

</details>

> 💡 After a refused write, what was written before **stays**; run the command again and the files that exist are
> skipped.

[▲ Back to top](#-table-of-contents)

---

### `scaffold_library`

Makes the files of a new library in its folder: the two steps in one call.

**Parameters:**
* `folder` (*Path*): The folder of the library (`.` for the current one); it is made if it does not exist.
* `force` (*bool*, keyword-only, default `False`): Overwrite the files that exist; without it they are skipped.
* `dry_run` (*bool*, keyword-only, default `False`): Write nothing, only report what would happen.
* `year` (*int | None*, keyword-only, default `None`): The year for `YEAR`; `None` means the current year.
* `templates_root` (*Path | None*, keyword-only, default `None`): The folder with the templates; `None` means
  those of the installed package.

**Returns:**
* `ScaffoldReport`: What was made, overwritten and skipped.

**Raises:**
* `GuideError`: Everything `plan_scaffold` and `write_scaffold` raise.

**Example usage:**
```python
scaffold_library(Path("simplibs-json"), year=2026)["folders"]     # -> ['docs', '__DOC__/_tools']
scaffold_library(Path("simplibs-x.y"), dry_run=True)              # -> raises: a dot is not allowed in the name
scaffold_library(Path("simplibs-async"), dry_run=True)            # -> raises: `simplibs.async` cannot be imported
```

**Why `resolve()` first.** The library is named by its folder, and `.` is the folder the shell stands in; after
`resolve()` it has the name of the folder it stands for.

**Under the hood:**
```python
# 1. The folder is resolved, so that `.` has the name of the folder it stands for
root = folder.resolve()

# 2. The plan, then the writing
plan = plan_scaffold(root.name, year if year is not None else date.today().year, templates_root)
return write_scaffold(root, plan, force=force, dry_run=dry_run)
```

[▲ Back to top](#-table-of-contents)

---

### `ScaffoldPlan`

The answer of `plan_scaffold`: the whole library in memory. The content of every file is in it, already with the
tokens filled in, so a command can count, list or show it and the writing needs no templates any more. A
`TypedDict`.

| Attribute | Type | Description |
|---|---|---|
| `folders` | `list[str]` | The folders that are made although no file lies in them, relative to the library folder, written with `/`. |
| `files` | `dict[str, bytes]` | The files in the order of the manifest: the path relative to the library folder (with `/`) and the whole content in bytes. |

*Why bytes.* A file of the kind `copy` must be the template byte for byte, and bytes keep the line ends as they
are (LF, by the guide); text would be changed by the platform when it is written.

**Under the hood:**
```python
class ScaffoldPlan(TypedDict):
    folders: list[str]
    files: dict[str, bytes]
```

[▲ Back to top](#-table-of-contents)

---

### `ScaffoldReport`

The answer of `write_scaffold`: what happened to each path. A `TypedDict`.

| Attribute | Type | Description |
|---|---|---|
| `folders` | `list[str]` | The folders that were made. |
| `created` | `list[str]` | The files that did not exist and were written. |
| `overwritten` | `list[str]` | The files that existed and were written again (only with `force`). |
| `skipped` | `list[str]` | The files that existed and were left as they are. |

**Under the hood:**
```python
class ScaffoldReport(TypedDict):
    folders: list[str]
    created: list[str]
    overwritten: list[str]
    skipped: list[str]
```

[▲ Back to top](#-table-of-contents)

---

### What a new library gets

The list comes from `MANIFEST.toml` of the package: **17 files** and **2 folders**. The kind of a file says what is
done with its template ([chapter 3 of the structure guide](../../structure/README_GUIDE_STRUCTURE.md#3-five-kinds-of-file)).

| Kind | What the generator does | Files |
|---|---|---|
| `copy` (9) | the template, byte for byte | `.gitignore`, `.gitattributes`, `.github/workflows/tests.yml`, and the six tools of `__DOC__/_tools/`: `_create_files.py`, `_create_files_batch.txt`, `_create_code_zip.py`, `_fix_line_endings.py`, `_create_batch.py`, `_create_bare_batch.py` |
| `tokens` (1) | the tokens are filled in; nothing is left for the author | `LICENSE` |
| `fill` (6) | the tokens are filled in; the rest is left for the author | `pyproject.toml`, `CHANGELOG.md`, `README.md`, `src/simplibs/<IMPORT>/__init__.py`, `tests/test_public_api.py`, `tests/test_architecture.py` |
| `empty` (1) | an empty file that only has to exist | `src/simplibs/<IMPORT>/py.typed` |

The folders that no file would make: `docs` and `__DOC__/_tools`.

The batch template `_create_files_batch.txt` is not empty: it holds a short header and a trial entry that makes the file
`_create_files_test.txt`, so the first run of `_create_files.py` shows that the script and the batch work.

The templates and the manifest are the data of the package (`src/simplibs/guide/templates/`); this package reads
them and does not describe each one. What a file is for, and how it is filled in, is in
[chapter 4 of the structure guide](../../structure/README_GUIDE_STRUCTURE.md#4-file-by-file).

[▲ Back to top](#-table-of-contents)

---

### How a file is made

The small steps behind `plan_scaffold` and `write_scaffold`. They are not exported.

| Step | What it does |
|---|---|
| `build_file_content` | the content of one file by its kind: empty, the template as it is, or the template with the tokens filled in |
| `fill_tokens` | puts the values in place of the tokens of a text, in **one pass** |
| `read_about_text` | the text of `files/ABOUT_SIMPLIBS.md.tmpl`, which is the whole value of the token `ABOUT` |
| `validate_no_target_conflicts` | walks the whole plan against the disk once, before the first write |

`ABOUT` is the one token whose value is a file, and that file is not a file of the library, so it is not listed in
the manifest; `read_about_text` reads it from its own place and reports its absence with its own error.

**The shape of a token.**

```python
TOKEN_PATTERN: Final[re.Pattern[str]] = re.compile(r"@@([A-Z]+)@@")
```

Capital letters only, no digits and no underscore, so a token is a plain word and a stray `@@` in a text is not
taken for one.

<details>
<summary>🔍 Under the hood: <code>build_file_content</code> and <code>fill_tokens</code></summary>

```python
# 1. An empty file has no source
kind = entry["kind"]
if kind == "empty":
    return b""

# 2. The template as bytes; a `copy` is exactly this
data = (templates_root / entry["source"]).read_bytes()
if kind == "copy":
    return data

# 3. `tokens` and `fill` fill the tokens in; what `fill` leaves for the author is only checked later
return fill_tokens(data.decode("utf-8"), tokens, f"the template {entry['source']!r}").encode("utf-8")
```

```python
# 1. One pass: a value is not searched for tokens again
def replace(match: re.Match[str]) -> str:
    name = match.group(1)
    if name not in tokens:
        raise_unknown_token_error(name, where, sorted(tokens))
    return tokens[name]

return TOKEN_PATTERN.sub(replace, text)
```

</details>

<details>
<summary>🔍 Under the hood: <code>validate_no_target_conflicts</code></summary>

```python
# 1. The folder of the library itself must be a folder, or must not exist
if root.exists() and not root.is_dir():
    _raise_target_conflict_error(str(root), "it is a file, but a folder is needed")

# 2. Every part of a path but the last must be a folder, or must not exist
for target in [*plan["folders"], *plan["files"]]:
    parts = target.split("/")
    for count in range(1, len(parts)):
        ancestor = root.joinpath(*parts[:count])
        if ancestor.exists() and not ancestor.is_dir():
            _raise_target_conflict_error(str(ancestor), "it is a file, but a folder is needed")

# 3. The last part of a folder must be a folder, the last part of a file must not be one
for target in plan["folders"]:
    path = root / target
    if path.exists() and not path.is_dir():
        _raise_target_conflict_error(str(path), "it is a file, but a folder is needed")
for target in plan["files"]:
    path = root / target
    if path.is_dir():
        _raise_target_conflict_error(str(path), "it is a folder, but a file is needed")
```

</details>

> 💡 The parts of a path are taken **below** the root, so a file standing in the place of the library folder itself
> would pass step 2; step 1 looks at it first.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](../README_GUIDE_EXCEPTIONS.md); the name starts with `GUIDE_`. The errors of the name and of the
manifest come through `plan_scaffold` too; they are listed with their own packages.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR` | `plan_scaffold` | a template or a target uses a token that is not on the list; the error names the place and the tokens that exist |
| `GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR` | `plan_scaffold` | the template `files/ABOUT_SIMPLIBS.md.tmpl` does not exist (a broken install) |
| `GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR` | `write_scaffold` | the folder of the library or a part of a path is a file where a folder is needed, or a file of the plan is a folder |
| `GUIDE_SCAFFOLD_WRITE_FAILED_ERROR` | `write_scaffold` | the disk refuses to write a folder or a file |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#-logicscaffold_library--make-a-new-library)

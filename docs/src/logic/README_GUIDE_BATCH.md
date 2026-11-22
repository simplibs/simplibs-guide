# 📥 `guide/logic/batch` — Many Files From One Text

**A text with many files in, the files on the disk out — checked first, written after.**

A *batch* is one text that holds many files, each started by a marker line, so that a whole set of files travels
as one piece. The `batch` package cuts a batch, checks every path, and writes the files. It is the same work as
the script `_create_files.py` of a library, and the command [`simplibs-guide create-files`](@@A:cli@@) runs it.
The package holds three functions and the type of their answer.

```python
from pathlib import Path
from simplibs.guide import plan_batch, write_batch

plan = plan_batch("# >>> src/a.py\nprint(1)\n# >>> README.md\nHello\n")
write_batch(Path("out"), plan)["files"]
# -> ['src/a.py', 'README.md']
```

The three functions are one job in two steps and a shortcut:

| You want to … | Use |
|---|---|
| cut a text into files and check every path, writing nothing | `plan_batch` |
| write a plan into a folder, or only see what would happen | `write_batch` |
| do both for a batch **file**, as the command does | `create_files` |

### The format of a batch

| Part | Rule |
|---|---|
| The marker | a line that **starts** with `# >>> ` and a relative path; it begins a file |
| The content | everything up to the next marker, without the empty lines around it |
| The text before the first marker | belongs to no file and is dropped |
| An empty content | an empty file (`py.typed`); any other file ends with **one** newline, written as UTF-8 with LF |

The rules of the authors' workflow around a batch (the names, the numbers, why a batch and not many files) are in
[the workflow guide](../../collaboration/README_GUIDE_WORKFLOW.md#the-batch-many-files-in-one-text).

## A note on the order: check everything, then write

`plan_batch` cuts the text and checks every path **in memory**, and `write_batch` checks every destination against
the disk **before the first byte is written**. A wrong path, a path listed twice or a folder where a file belongs
never leaves half of a batch. Only a failure of the disk in the middle (no rights, no space) can leave some files
written; the error says so, and running the command again writes the whole batch again.

## A note on files that exist

A file that exists is **written again** and named in `overwritten`; nothing is asked. *Why:* a batch is a set of
files the author has just agreed on, and it is meant to replace the files it names. `dry_run` shows which ones
would be overwritten. A *folder* where a file belongs is refused, never replaced.

## A note on the marker

A marker at the start of a line is **always** a marker. The pattern cannot tell a marker from a line of a
content that looks like one, so a content must not hold such a line; a document that has to show a marker writes
it inside a sentence. *Why it is written out again:* the pattern is the one of the script `_create_files.py`, and a
batch made for the script must work here, so a test keeps the two equal.

---

## 🧭 Table of Contents

* [`create_files`](#create_files)
* [`plan_batch`](#plan_batch)
* [`write_batch`](#write_batch)
* [`BatchReport`](#batchreport)
* [How the text is cut and the paths are checked](#how-the-text-is-cut-and-the-paths-are-checked)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#@@A:batch@@)

---

### `create_files`

Reads a batch file and makes its files in a folder: the plan, then the writing.

**Parameters:**
* `folder` (*Path*): The folder the files are made in (`.` for the current one); it is made if it does not exist.
* `batch` (*Path | None*, default `None`): The batch file. `None` means `_create_files_batch.txt` **in the
  folder**.
* `dry_run` (*bool*, keyword-only, default `False`): Write nothing, only report what would happen.
* `allowed_roots` (*Collection[str]*, keyword-only, default `()`): The first folders a path may start with; empty
  means any.

**Returns:**
* `BatchReport`: What was written, and which files existed before.

**Raises:**
* `GuideError`: Everything `plan_batch` and `write_batch` raise, and `GUIDE_BATCH_MISSING_ERROR` or
  `GUIDE_BATCH_UNREADABLE_ERROR` for the batch file ([the table](#errors-of-this-package)).

**Example usage:**
```python
Path("batch.txt").write_text("# >>> src/a.py\nprint(1)\n# >>> README.md\nHello\n")
create_files(Path("out"), Path("batch.txt"))["files"]
# -> ['src/a.py', 'README.md']
create_files(Path("out"), Path("nobatch.txt"))     # -> raises: the batch file does not exist
create_files(Path("out"))                          # -> raises: no `_create_files_batch.txt` in `out`
```

**Why the default batch lies in the folder.** The script of a library looks for `_create_files_batch.txt` next to
itself, and so does the command; a batch **named** by the caller is resolved from where the caller stands.

**Under the hood:**
```python
# 1. The folder is resolved, so that `.` has the name of the folder it stands for; the default batch lies in it
root = folder.resolve()
batch_path = batch.resolve() if batch is not None else root / DEFAULT_BATCH_NAME

# 2. The plan, then the writing
plan = plan_batch(read_batch_text(batch_path), allowed_roots=allowed_roots)
return write_batch(root, plan, dry_run=dry_run)
```

[▲ Back to top](#-table-of-contents)

---

### `plan_batch`

Cuts the text of a batch into the files it holds. Any wrong path stops everything before a file is written, and
nothing touches the disk.

**Parameters:**
* `text` (*str*): The text of the batch: files split by marker lines.
* `allowed_roots` (*Collection[str]*, keyword-only, default `()`): The first folders a path may start with, for
  example `("src", "tests")`; empty means any.

**Returns:**
* `dict[str, str]`: The content of every file by its path, relative to the folder and written with `/`, in the
  order of the batch. The content is **not encoded yet**: it is the text as it was cut out.

**Raises:**
* `GuideError` (`GUIDE_BATCH_EMPTY_ERROR`): The text has no marker line.
* `GuideError` (`GUIDE_BATCH_PATH_INVALID_ERROR`): A path has a drive, a root or `..`, or names no file.
* `GuideError` (`GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR`): A path starts outside `allowed_roots`.
* `GuideError` (`GUIDE_BATCH_DUPLICATE_PATH_ERROR`): One path is listed twice.

**Example usage:**
```python
text = "# >>> src/a.py\nprint(1)\n# >>> README.md\nHello\n"
plan_batch(text)                                   # -> {'src/a.py': 'print(1)', 'README.md': 'Hello'}
plan_batch("# >>> src\\a.py\nx")                   # -> {'src/a.py': 'x'}   a backslash is a separator everywhere
plan_batch("# >>> src/py.typed\n")                 # -> {'src/py.typed': ''}   an empty content stays empty
plan_batch(text, allowed_roots=("src",))           # -> raises: `README.md` does not start in `src`
plan_batch("# >>> ../x\nhi")                       # -> raises: the path leaves the folder
plan_batch("hello")                                # -> raises: no marker line
plan_batch("# >>> a\nx\n# >>> a\ny")                # -> raises: `a` is listed twice
```

**Why a path listed twice is an error.** The later block would silently replace the earlier one; most likely the
author pasted a block twice or forgot to change a path.

**Why `plan_batch` returns a `dict`.** It keeps the order in which the files were written in the batch, and the
plan can be read and compared as plain text.

**Under the hood:**
```python
# 1. Every block of the text, its path cleaned and checked; a path listed twice would have the later block overwrite the earlier one
plan: dict[str, str] = {}
for path_text, content in split_batch(text):
    path = parse_batch_path(path_text, allowed_roots)
    if path in plan:
        raise_batch_duplicate_path_error(path)
    plan[path] = content

return plan
```

[▲ Back to top](#-table-of-contents)

---

### `write_batch`

Writes the files of a plan into a folder — the only place of the package that touches the disk.

**Parameters:**
* `root` (*Path*): The folder the paths of the plan are relative to; it is made if it does not exist.
* `plan` (*dict[str, str]*): The content of every file by its path, as `plan_batch` returns it.
* `dry_run` (*bool*, keyword-only, default `False`): Write nothing, only report what would happen.

**Returns:**
* `BatchReport`: What was written, and which files existed before.

**Raises:**
* `GuideError` (`GUIDE_BATCH_PATH_INVALID_ERROR`): A part above a file exists as a file; a folder stands where a
  file belongs; or the path leads out of the folder through a link.
* `GuideError` (`GUIDE_BATCH_WRITE_FAILED_ERROR`): `root` is a file, or the disk refuses a write.

**Example usage:**
```python
plan = plan_batch("# >>> src/a.py\nprint(1)\n# >>> README.md\nHello\n")
write_batch(Path("out"), plan, dry_run=True)["written"]     # -> False
write_batch(Path("out"), plan)["written"]                   # -> True
write_batch(Path("out"), plan)["overwritten"]               # -> ['src/a.py', 'README.md']
write_batch(Path("out/src/a.py"), plan)                     # -> raises: `out/src/a.py` is a file, a folder is needed
```

**Why a failure of the disk is one error.** An `OSError` from the writing would reach the person as a traceback, so
it becomes the same card as every other error; its advice says that the files already written stay and that
running the command again writes the whole batch again.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The folder itself must be a folder, or must not exist
root = root.resolve()
if root.exists() and not root.is_dir():
    raise_batch_write_failed_error(str(root), "it is a file, but a folder is needed")

# 2. Every destination is checked first, so that a clash never leaves half of a batch
for path in plan:
    validate_batch_destination(root, path)

# 3. Which files exist now; they are written again
overwritten = [path for path in plan if (root / path).exists()]

# 4. The writing; a preview skips it
if not dry_run:
    try:
        for path, content in plan.items():
            destination = root / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(encode_content(content))
    except OSError as error:
        # 5. The disk refused: a message with the way out, not a traceback
        raise_batch_write_failed_error(str(error.filename or root), error.strerror or str(error))

return {"folder": str(root), "files": list(plan), "overwritten": overwritten, "written": not dry_run}
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `BatchReport`

The answer of `write_batch` (and so of `create_files`). A `TypedDict`, so it is a plain `dict` at run time. With
`dry_run` it is the same as without it, except for `written`, so the preview cannot differ from the real run.

| Attribute | Type | Description |
|---|---|---|
| `folder` | `str` | The folder the files belong to, as an absolute path. |
| `files` | `list[str]` | Every file of the batch, relative to the folder and written with `/`, in the order of the batch. |
| `overwritten` | `list[str]` | The files among them that existed before and were written again. |
| `written` | `bool` | `True` when the files are on the disk, `False` for a preview with `dry_run`. |

*Why two lists.* `files` keeps the order of the batch, `overwritten` says which of them already existed, so the
printing can say `Created` or `Overwritten` for each file in the order the author wrote them.

**Under the hood:**
```python
class BatchReport(TypedDict):
    folder: str
    files: list[str]
    overwritten: list[str]
    written: bool
```

[▲ Back to top](#-table-of-contents)

---

### How the text is cut and the paths are checked

The small steps behind `plan_batch` and `write_batch`. They are not exported; they are here because they decide
what a batch means.

| Step | What it does |
|---|---|
| `split_batch` | cuts the text at the markers; the text before the first marker is dropped; the spaces and the line end after a path, and the line ends and empty lines at both ends of a block, are cut off |
| `parse_batch_path` | cleans one path and refuses what leaves the folder |
| `validate_batch_destination` | checks one path against the disk, before anything is written |
| `encode_content` | an empty content stays empty; any other ends with one newline, as UTF-8 |
| `read_batch_text` | reads the batch file; line ends are read as the script reads them, so a batch written on Windows cuts the same; a BOM at the start of the file is dropped, because it would hide the first marker |

**The marker.**

```python
MARKER_PATTERN: Final[re.Pattern[str]] = re.compile(r"^# >>> (.+?)[ \t]*$", re.MULTILINE)
```

<details>
<summary>🔍 Under the hood: <code>split_batch</code></summary>

```python
# 1. Without a marker there is no file; a text of another kind must not pass quietly
matches = list(MARKER_PATTERN.finditer(text))
if not matches:
    raise_batch_empty_error()

# 2. A block runs from the end of its marker line to the start of the next marker, or to the end of the text
blocks = []
for index, match in enumerate(matches):
    end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
    blocks.append((match.group(1).rstrip(), text[match.end():end].strip("\r\n")))

return blocks
```

</details>

<details>
<summary>🔍 Under the hood: <code>parse_batch_path</code></summary>

```python
# 1. Both kinds of separator count on every system, so the same batch means the same thing on all of them
path = PureWindowsPath(text.strip())

# 2. Nothing may leave the folder: a drive, a root (`/x`, `C:/x`, `C:x`) or `..` anywhere
if path.anchor or ".." in path.parts:
    raise_batch_path_invalid_error(text, "it leaves the folder (a drive, a root or `..`)")

# 3. A path must name a file; an empty one or a single `.` names nothing
if not path.parts:
    raise_batch_path_invalid_error(text, "it names no file")

# 4. The first folder may be limited to a list
if allowed_roots and path.parts[0] not in allowed_roots:
    raise_batch_root_not_allowed_error(text, tuple(allowed_roots))

return "/".join(path.parts)
```

</details>

**Why `PureWindowsPath`.** The script uses `Path`, which on Linux does not see `C:/x` as a drive and does not
split on a backslash. A batch is copied between machines, so the strict reading is used everywhere: a path that
would leave the folder on Windows is refused on Linux too.

<details>
<summary>🔍 Under the hood: <code>validate_batch_destination</code> and <code>encode_content</code></summary>

```python
# 1. Every part above the file must be a folder, or must not exist
parts = path.split("/")
for count in range(1, len(parts)):
    ancestor = root.joinpath(*parts[:count])
    if ancestor.exists() and not ancestor.is_dir():
        raise_batch_path_invalid_error(path, f"`{'/'.join(parts[:count])}` is a file, but a folder is needed")

# 2. A link inside the folder may lead out of it; the real place counts
destination = (root / path).resolve()
if not destination.is_relative_to(root):
    raise_batch_path_invalid_error(path, "it leads out of the folder through a link")

# 3. A file must not take the place of a folder
if destination.is_dir():
    raise_batch_path_invalid_error(path, "a folder of that name exists")
```

```python
# 1. The line end is always `\n`, so the file is the same on every system
return (content + "\n" if content else "").encode("utf-8")
```

</details>

> 💡 The text of a path is checked early (`parse_batch_path`), but only the disk can tell about a link, so that
> check waits for `write_batch`.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](@@A:errors@@); the name starts with `GUIDE_`. All of them are raised before the
first file is written, except `GUIDE_BATCH_WRITE_FAILED_ERROR`, which can come from the disk in the middle.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_BATCH_MISSING_ERROR` | `create_files` | the batch file does not exist |
| `GUIDE_BATCH_UNREADABLE_ERROR` | `create_files` | the batch file cannot be read, or is not UTF-8 |
| `GUIDE_BATCH_EMPTY_ERROR` | `plan_batch` | the text has no marker line |
| `GUIDE_BATCH_PATH_INVALID_ERROR` | `plan_batch`, `write_batch` | a path has a drive, a root or `..`, or names no file; or, against the disk, a file stands where a folder is needed, a folder where a file belongs, or a link leads out of the folder |
| `GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR` | `plan_batch` | a path starts outside `allowed_roots` |
| `GUIDE_BATCH_DUPLICATE_PATH_ERROR` | `plan_batch` | one path is listed twice |
| `GUIDE_BATCH_WRITE_FAILED_ERROR` | `write_batch` | `root` is a file, or the disk refuses to write a folder or a file |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#@@A:batch@@)

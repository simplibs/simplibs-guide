# 📥 `guide/logic/pack_and_unpack_batches` — Many Files From One Text

**A text with many files in, the files on the disk out — checked first, written after.**

A *batch* is one text that holds many files, each started by a marker line, so that a whole set of files travels
as one piece. The `pack_and_unpack_batches` package cuts a batch, checks every path, and writes the files; and the other way round, it packs
the files of a folder into a batch. The first is the same work as the script `_create_files.py` of a library, and the command
[`simplibs-guide create-files`](../README_GUIDE_CLI.md) runs it; the second is the work of the scripts `_create_batch.py` and
`_create_bare_batch.py`, and the commands `create-batch` and `create-bare-batch` run it. The package holds five functions and
the two types of their answers.

```python
from pathlib import Path
from simplibs.guide import plan_batch, write_batch

plan = plan_batch("# >>> src/a.py\nprint(1)\n# >>> README.md\nHello\n")
write_batch(Path("out"), plan)["files"]
# -> ['src/a.py', 'README.md']
```

Three functions are one job in two steps and a shortcut, and two more make the batch itself:

| You want to … | Use |
|---|---|
| cut a text into files and check every path, writing nothing | `plan_batch` |
| write a plan into a folder, or only see what would happen | `write_batch` |
| do both for a batch **file**, as the command does | `create_files` |
| pack the text files of a folder into one batch: the reverse of `create_files` | `create_batch` |
| pack only the Python code of a folder, without its comments and docstrings, to be read | `create_bare_batch` |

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

## A note on the way back

`create_batch` writes every file as `create_files` will read it, so a folder that is packed and made again comes back the same,
apart from what the reading normalizes: the line end is LF, the empty lines at the edges of a file are cut and one final
newline is added (the same normalization `create_files` does when it writes), an empty file stays empty, and a BOM is kept. The
blocks are separated by one empty line. *Why:* it is the rule that `create_files` already applies, so the way there and the way
back agree, and a test packs a folder, makes the files again and compares them with that rule.

## A note on what is left out, and that it is said

Nothing is left out silently. A file that is left out is named with its reason in `skipped`, and the commands print a line
`Left out: <path> (<reason>)` for it. A file is left out when it is **not UTF-8 text** (it has a zero byte, is not valid UTF-8, or
the disk refuses to read it), when it has **a line that starts with `# >>> `** (`create_files` would cut it in two; this is not
an error, the file is only left out), and, in the bare variant, when it is a `.py` that **cannot be parsed**. The batch itself is
left out when it lies inside the folder. Files of another kind than `.py` are not selected for a bare batch at all, so they are
not listed.

The files come from the **same walk as the zip** (`collect_archive_files` of the package `archive`), so the lists of what git
leaves out stay in one place. This is the one place where `pack_and_unpack_batches` reaches into `archive_library`, and it is `pack_batch` that does it.

A preview refuses what is wrong with the call: a folder that does not exist, a negative depth and a batch that is a folder
raise their errors in a preview too, checked in that order (folder, depth, batch). Only "nothing to pack" is different: a
preview reports an empty list and what was left out, so the reason can be seen, and only a real run, which would write an
empty batch, raises `GUIDE_BATCH_NOTHING_TO_PACK_ERROR`.

## A note on the bare batch

`create_bare_batch` is **lossy on purpose**. Its text is made for reading (for example by an assistant, to save credit) and never
for making files from; the name `_bare_batch.txt` keeps it from being taken for the whole batch that `create_files` can unpack.
What is removed: every real docstring (in any quotes), the block `_DESIGN_NOTES` of the top level, every line that holds nothing
but a comment (of any indentation, a shebang included), a BOM, and the empty lines, except inside strings, one after the
imports and one before each function or class of the top level. `...` stands where a docstring was the only statement, or shared a
line with code. What stays: a comment after code, and every other string, even a triple-quoted one, because it is data. A file with
nothing left is only its marker line, and the marker line of every file is followed by one empty line.

---

## 🧭 Table of Contents

* [`create_files`](#create_files)
* [`plan_batch`](#plan_batch)
* [`write_batch`](#write_batch)
* [`BatchReport`](#batchreport)
* [`create_batch`](#create_batch)
* [`create_bare_batch`](#create_bare_batch)
* [`BatchBuildReport`](#batchbuildreport)
* [How the text is cut and the paths are checked](#how-the-text-is-cut-and-the-paths-are-checked)
* [How a folder is packed](#how-a-folder-is-packed)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#️-logicpack_and_unpack_batches--make-the-files-of-a-batch)

---

### `create_files`

Reads a batch file and makes its files in a folder: the plan, then the writing.

**Parameters:**
* `folder` (*Path*): The folder the files are made in (`.` for the current one); it is made if it does not exist.
* `batch` (*Path*): The batch file. It is always named: a relative path is taken from where the caller stands, not
  from `folder`.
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
create_files(Path("out"), Path("batch.txt"), dry_run=True)["written"]     # -> False
```

**Why the batch is always named.** The function looks for nothing by itself, and it never reads or runs anything from
`__DOC__/_tools/`. A relative path is resolved from where the caller stands, and the folder the files are made in is a separate
argument, as with `git -C`. The script `_create_files.py` of a library has its own default, the batch next to itself; this
function has none.

**Under the hood:**
```python
# 1. The folder is resolved, so that `.` has the name of the folder it stands for; the batch is resolved from where the caller stands
root = folder.resolve()
batch_path = batch.resolve()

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

### `create_batch`

Packs the text files of a folder into one batch: the reverse of `create_files`. With `dry_run` it only lists what would be packed.

**Parameters:**
* `folder` (*Path*): The folder to pack. The paths in the batch start in this folder itself, not in its parent.
* `output` (*Path | None*, keyword-only, default `None`): The batch to write. `None` means `<folder name>_batch.txt` in the
  **current folder**.
* `dry_run` (*bool*, keyword-only, default `False`): List the files and write nothing.
* `max_depth` (*int | None*, keyword-only, default `None`): How many folders deep a file may lie: `0` for the files of the folder
  itself, `1` for one level of folders below it, and so on. `None` means any depth.

**Returns:**
* `BatchBuildReport`: The folder, the batch, the packed paths, the files that were left out with the reason, whether the batch was
  written and its size.

**Raises:**
* `GuideError` (`GUIDE_BATCH_FOLDER_MISSING_ERROR`): The folder does not exist or is not a folder.
* `GuideError` (`GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR`): `max_depth` is below zero.
* `GuideError` (`GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR`): The path of the batch is a folder that exists.
* `GuideError` (`GUIDE_BATCH_NOTHING_TO_PACK_ERROR`): No file is left to pack. Only a real run raises it; a preview lists what was left out.
* `GuideError` (`GUIDE_BATCH_WRITE_FAILED_ERROR`): The disk refuses the write.

**Example usage:**
```python
# A folder `simplibs-text` with README.md, src/simplibs/text/__init__.py, src/simplibs/text/shout.py, tests/test_a.py,
# a picture logo.png and, besides them, `__DOC__/` and `dist/`
report = create_batch(Path("simplibs-text"), dry_run=True)
report["files"]                                                   # -> ['README.md', 'src/simplibs/text/__init__.py', 'src/simplibs/text/shout.py', 'tests/test_a.py']
report["skipped"]                                                 # -> {'logo.png': 'not UTF-8 text'}
create_batch(Path("simplibs-text"), dry_run=True, max_depth=0)["files"]   # -> ['README.md']
report = create_batch(Path("simplibs-text"))
Path(report["output"]).name                                       # -> 'simplibs-text_batch.txt'
report["written"]                                                 # -> True
create_batch(Path("nofolder"))                                    # -> raises: the folder does not exist
create_batch(Path("simplibs-text"), max_depth=-1)                 # -> raises: the depth is below zero
```

**Why the batch goes to the current folder.** It is the same rule as for the zip (`<folder name>.zip` in the current folder): the
result is where the person stands, and not inside the folder that is packed. When the batch does lie inside the folder, it is left
out of itself, by its resolved path. A batch that exists is written again, as `create_files` writes a file that exists.

**Under the hood:**
```python
# 1. Every text file, whole: the packing needs no filter and no shaping
return pack_batch(folder, output=output, default_suffix="_batch.txt", dry_run=dry_run, max_depth=max_depth)
```

[▲ Back to top](#-table-of-contents)

---

### `create_bare_batch`

Packs the Python code of a folder into one batch, without comments, docstrings and design notes, or with `dry_run` only lists what
would be packed. The text is for **reading**, never for making files from ([the note on the bare batch](#a-note-on-the-bare-batch)).

**Parameters:** the same as `create_batch`, except that `output` defaults to `<folder name>_bare_batch.txt` in the current folder.

**Returns:**
* `BatchBuildReport`: The same as for `create_batch`; only the `.py` files are in `files`.

**Raises:** the same as `create_batch`.

**Example usage:** a file of the folder, and what its block holds in the bare batch.
```python
def shout(text: str) -> str:
    """Make a text loud."""
    # upper
    return text.upper()  # loud
```
```python
report = create_bare_batch(Path("simplibs-text"))
report["files"]                                                   # -> ['src/simplibs/text/__init__.py', 'src/simplibs/text/shout.py', 'tests/test_a.py']
Path(report["output"]).name                                       # -> 'simplibs-text_bare_batch.txt'
```
```
# >>> src/simplibs/text/shout.py

def shout(text: str) -> str:
    return text.upper()  # loud
```

**Under the hood:**
```python
# 1. Only the `.py` files, each stripped, with one empty line under its marker line
return pack_batch(
    folder,
    output=output,
    default_suffix="_bare_batch.txt",
    dry_run=dry_run,
    max_depth=max_depth,
    only_extension=".py",
    shape=strip_python_source,
    blank_under_marker=True,
)
```

[▲ Back to top](#-table-of-contents)

---

### `BatchBuildReport`

The answer of `create_batch` and `create_bare_batch`. A `TypedDict`, so it is a plain `dict` at run time. With `dry_run` it is the
same as without it, except for `written` and `size_kb`, so the preview cannot differ from the real run.

| Attribute | Type | Description |
|---|---|---|
| `folder` | `str` | The folder that was packed, as an absolute path. |
| `output` | `str` | The batch that was written, or would be written with `dry_run`, as an absolute path. |
| `files` | `list[str]` | The paths in the batch, relative to the folder and written with `/`, in the order they are packed. |
| `skipped` | `dict[str, str]` | The files that were left out, by path, with the reason, in the order of the walk. |
| `written` | `bool` | `True` when the batch is on the disk, `False` for a preview. |
| `size_kb` | `int` | The size of the batch in kilobytes, rounded up; `0` only when it was not written. |

*Why `skipped`.* A batch that is not the whole folder must say so instead of looking complete, so every file that was left out is
named with its reason.

**Under the hood:**
```python
class BatchBuildReport(TypedDict):
    folder: str
    output: str
    files: list[str]
    skipped: dict[str, str]
    written: bool
    size_kb: int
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

### How a folder is packed

The small steps behind `create_batch` and `create_bare_batch`. They are not exported; they are here because they decide what a
batch holds.

| Step | What it does |
|---|---|
| `pack_batch` | the core of both: the checks, the walk, reading, the marker check, the report and the writing; the two functions differ in three things only, and each is a parameter (`only_extension`, `shape`, `blank_under_marker`) |
| `read_batch_source` | reads one file as the text of a block, with LF as the line end; `None` for a zero byte, text that is not UTF-8 or a file the disk refuses; a BOM stays as a character of the text |
| `make_batch_block` | the marker line and the content as `split_batch` will read it: without the empty lines around it, one line end at the end; only the marker line for an empty content |
| `is_within_depth` | whether a file lies at most `max_depth` folders deep |
| `NOT_TEXT_REASON`, `NOT_PYTHON_REASON`, `MARKER_LINE_REASON` | the three reasons in `skipped`: `not UTF-8 text`, `not valid Python`, ``has a line that starts with `# >>> ` `` |
| `strip_python_source` | the text of one `.py` file without comments, docstrings and design notes (with the four helpers `find_python_docstrings`, `find_comment_lines`, `find_string_lines` and `layout_python_code`) |

<details>
<summary>🔍 Under the hood: <code>pack_batch</code></summary>

```python
# 1. The folder must exist, and the depth must make sense
folder = folder.resolve()
validate_batch_folder_exists(folder)
validate_batch_max_depth(max_depth)

# 2. The batch: given, or named after the folder and put in the current folder
batch_path = (output if output is not None else Path.cwd() / f"{folder.name}{default_suffix}").resolve()
validate_batch_output(batch_path)

# 3. The files of the walk, without the batch itself when it lies inside the folder, those that lie too deep and those of another kind
candidates = [
    path
    for path in collect_archive_files(folder)
    if (folder / path).resolve() != batch_path
    and is_within_depth(path, max_depth)
    and (only_extension is None or path.suffix == only_extension)
]

# 4. Every file is read, shaped and checked: a text goes into a block, the others are left out and named with the reason
blocks: list[str] = []
paths: list[str] = []
skipped: dict[str, str] = {}
for path in candidates:
    name = path.as_posix()
    text = read_batch_source(folder / path)
    if text is None:
        skipped[name] = NOT_TEXT_REASON
        continue
    if shape is not None:
        try:
            text = shape(text)
        except ValueError:
            skipped[name] = NOT_PYTHON_REASON
            continue
    if MARKER_PATTERN.search(text):
        skipped[name] = MARKER_LINE_REASON
        continue
    paths.append(name)
    blocks.append(make_batch_block(name, text, blank_under_marker=blank_under_marker))

# 5. A preview writes nothing, and says what it found even when that is nothing
report: BatchBuildReport = {
    "folder": str(folder),
    "output": str(batch_path),
    "files": paths,
    "skipped": skipped,
    "written": False,
    "size_kb": 0,
}
if dry_run:
    return report

# 6. An empty batch is not written
if not blocks:
    raise_batch_nothing_to_pack_error(folder, len(skipped))

# 7. The blocks are separated by one empty line; the disk may refuse, and that is a message, not a traceback
try:
    batch_path.parent.mkdir(parents=True, exist_ok=True)
    batch_path.write_bytes("\n".join(blocks).encode("utf-8"))
except OSError as error:
    raise_batch_write_failed_error(str(error.filename or batch_path), error.strerror or str(error))

report["written"] = True
report["size_kb"] = (batch_path.stat().st_size + 1023) // 1024
return report
```

</details>

<details>
<summary>🔍 Under the hood: <code>strip_python_source</code></summary>

```python
# 1. A BOM at the start (some editors write one) is not Python and not code to read: it goes first
text = text.removeprefix("\ufeff")

# 2. Only Python can be stripped: when the parser or the tokenizer says it is not, the caller leaves the file out
try:
    tree = ast.parse(text)
    comment_rows = find_comment_lines(text)
except (SyntaxError, tokenize.TokenError) as error:
    raise ValueError(str(error)) from error

lines = text.split("\n")
dropped: set[int] = set(comment_rows)
replaced: dict[int, str] = {}

# 3. A docstring goes; where it was the only statement, or shares its line with code, `...` stands in its place
for expression, only_statement in find_python_docstrings(tree):
    first, last = expression.lineno, expression.end_lineno or expression.lineno
    before = lines[first - 1].encode("utf-8")[: expression.col_offset].decode("utf-8")
    after = lines[last - 1].encode("utf-8")[expression.end_col_offset or 0 :].decode("utf-8")
    dropped.update(range(first, last + 1))
    if before.strip() or only_statement:
        replaced[first] = f"{before}...{after}"
        dropped.discard(first)

# 4. The block `_DESIGN_NOTES = """..."""` goes whole
for node in tree.body:
    targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
    if any(isinstance(target, ast.Name) and target.id == "_DESIGN_NOTES" for target in targets):
        dropped.update(range(node.lineno, (node.end_lineno or node.lineno) + 1))

# 5. What is left, with the empty lines set
rows = [(row, replaced.get(row, line)) for row, line in enumerate(lines, 1) if row not in dropped]
return "\n".join(layout_python_code(rows, find_string_lines(tree), tree))
```

</details>

**Why the parser.** A docstring is not every triple-quoted string (a template or a fixture is data), triple quotes can stand inside
an ordinary string, a `#` can stand inside a string, and a function whose body was only a docstring would be left without a body.
The standard library (`ast`, `tokenize`) knows all of it and is no dependency: the script `_create_bare_batch.py` of a library has
the same code in one file.

> 💡 A BOM at the start of a `.py` file would not parse, and the file would be left out as not Python. In the bare batch it is
> dropped before the parsing; in the whole batch it is kept.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](../README_GUIDE_EXCEPTIONS.md); the name starts with `GUIDE_`. All of them are raised before the
first file is written, except `GUIDE_BATCH_WRITE_FAILED_ERROR`, which can come from the disk in the middle.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_BATCH_MISSING_ERROR` | `create_files` | the batch file does not exist |
| `GUIDE_BATCH_UNREADABLE_ERROR` | `create_files` | the batch file cannot be read, or is not UTF-8 |
| `GUIDE_BATCH_EMPTY_ERROR` | `plan_batch` | the text has no marker line |
| `GUIDE_BATCH_PATH_INVALID_ERROR` | `plan_batch`, `write_batch` | a path has a drive, a root or `..`, or names no file; or, against the disk, a file stands where a folder is needed, a folder where a file belongs, or a link leads out of the folder |
| `GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR` | `plan_batch` | a path starts outside `allowed_roots` |
| `GUIDE_BATCH_DUPLICATE_PATH_ERROR` | `plan_batch` | one path is listed twice |
| `GUIDE_BATCH_WRITE_FAILED_ERROR` | `write_batch`, `create_batch`, `create_bare_batch` | `root` is a file, or the disk refuses to write a folder, a file or the batch |
| `GUIDE_BATCH_FOLDER_MISSING_ERROR` | `create_batch`, `create_bare_batch` | the folder to pack does not exist or is not a folder |
| `GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR` | `create_batch`, `create_bare_batch` | the path of the batch to write is a folder |
| `GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR` | `create_batch`, `create_bare_batch` | `max_depth` is below zero |
| `GUIDE_BATCH_NOTHING_TO_PACK_ERROR` | `create_batch`, `create_bare_batch` | no file is left to pack; a real run only, a preview lists what was left out |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#️-logicpack_and_unpack_batches--make-the-files-of-a-batch)

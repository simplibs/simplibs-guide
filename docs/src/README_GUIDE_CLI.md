# ⌨️ `guide/cli` — The Six Commands

**The command line of the library: `new`, `check`, `zip`, `create-files`, `create-batch` and `create-bare-batch`.**

The `cli` package is the command `simplibs-guide`. Each command reads its arguments, calls the package `logic/` and
prints; none holds logic of its own. The package exports one function, `run_cli`, which parses the arguments, runs
the command, prints an error with its advice and returns the exit code.

```text
$ simplibs-guide new simplibs-text --yes
$ simplibs-guide check simplibs-text
$ simplibs-guide zip simplibs-text
$ simplibs-guide create-files batch.txt -C simplibs-text
$ simplibs-guide create-batch simplibs-text
$ simplibs-guide create-bare-batch simplibs-text
```

The same commands run as `python -m simplibs.guide <command>`, for an environment where the script folder is not on
the path.

| Command | What it does | Asks? | Changes the disk? | Works through |
|---|---|---|---|---|
| [`new`](#new) | makes the files of a new library in a folder | yes (`--yes` skips it) | yes | [scaffold_library](logic/README_GUIDE_SCAFFOLD_LIBRARY.md) |
| [`check`](#check) | lists what is not ready for the upload | no | no | [check_library](logic/README_GUIDE_CHECK_LIBRARY.md) |
| [`zip`](#zip) | packs a folder into a zip | no | one new zip | [archive_library](logic/README_GUIDE_ARCHIVE_LIBRARY.md) |
| [`create-files`](#create-files) | makes the files of a batch | no | yes | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md) |
| [`create-batch`](#create-batch) | packs the text files of a folder into one batch | no | one new batch | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md) |
| [`create-bare-batch`](#create-bare-batch) | packs only the Python code of a folder, without its words, to be read | no | one new batch | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md) |

## A note on the exit codes

`run_cli` is the only function that turns errors into exit codes, so that the commands can raise and return plainly
and a test can call a command without a process.

| Code | When |
|---|---|
| `0` | the command did its work (`check`: found nothing) |
| `1` | a `GuideError` (printed to the error output with its advice); a question answered with no; `check` found something; the output was closed by its reader |
| `2` | a wrong usage: no command, a missing argument (such as the batch of `create-files`), an unknown option (from `argparse`) |
| `130` | Ctrl+C: `Cancelled.` is printed |

`--help` ends with `0`.

**A closed output.** A reader that stops reading (`simplibs-guide check | head`) closes the pipe, and the next line
that is printed raises `BrokenPipeError`. That is no failure of the command, so it gets no traceback: the output is
pointed at the null device and the code is `1`.

## A note on the one question

Only `new` asks, and the default is **no**: an empty line, a typo or a script without a terminal does not start the
writing. `--yes` is the way for a script. The other commands do not ask: `zip`, `create-batch` and `create-bare-batch` write one new file, and a batch that
`create-files` unpacks is written by the author for this very folder (`--dry-run` shows what it would do).

## A note on the text

The text of the commands is plain ASCII, so that it prints the same in every console, also on Windows. The words of
`zip`, `create-files`, `create-batch` and `create-bare-batch` are the words of the scripts `_create_code_zip.py`,
`_create_files.py`, `_create_batch.py` and `_create_bare_batch.py` of a library, so a person who knows one knows the other,
and a command and its script make the same batch.

---

## 🧭 Table of Contents

* [`run_cli`](#run_cli)
* [`new`](#new)
* [`check`](#check)
* [`zip`](#zip)
* [`create-files`](#create-files)
* [`create-batch`](#create-batch)
* [`create-bare-batch`](#create-bare-batch)
* [How the arguments and the lines are made](#how-the-arguments-and-the-lines-are-made)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#️-cli--the-command-simplibs-guide)

---

### `run_cli`

Runs the command line of the library and returns the exit code. It is the entry point of `pyproject.toml`
(`simplibs.guide.cli:run_cli`), and the generated wrapper passes the code on.

**Parameters:**
* `argv` (*Sequence[str] | None*, default `None`): The arguments after the name of the program; `None` means those
  of the command line.

**Returns:**
* `int`: `0`, `1`, `2` or `130`, as in [the table above](#a-note-on-the-exit-codes).

**Raises:** nothing: a `GuideError` and Ctrl+C are caught and become `1` and `130`.

**Example usage:**
```python
from simplibs.guide.cli import run_cli

run_cli(["zip", "simplibs-text", "--dry-run"])     # -> 0   the packed paths are printed
run_cli(["check", "simplibs-text"])                # -> 1   the findings are printed
run_cli(["check", "nope"])                         # -> 1   the error is printed to the error output
run_cli([])                                        # -> 2   a command is required
run_cli(["--help"])                                # -> 0
```

**Why `--help` and a wrong usage are caught here.** `argparse` ends them with `SystemExit`. Here that becomes the
exit code that is returned, so a test and a caller get a number and not an exception.

**Under the hood:**
```python
# 1. The arguments; `--help` and a wrong usage end in SystemExit, which becomes the exit code here
parser = build_parser()
try:
    arguments = parser.parse_args(argv)
except SystemExit as exit_signal:
    return exit_signal.code if isinstance(exit_signal.code, int) else 1

# 2. The command; the one error of the library is printed as it is, with its advice
try:
    return arguments.handler(arguments)
except GuideError as error:
    print(error, file=sys.stderr)
    return 1
except BrokenPipeError:
    silence_closed_stdout()
    return 1
except KeyboardInterrupt:
    print("Cancelled.", file=sys.stderr)
    return 130
```

[▲ Back to top](#-table-of-contents)

---

### `new`

Makes the files of a new library in a folder. The name of the library is the name of the folder.

```text
simplibs-guide new [folder] [-y] [--dry-run] [--force]
```

| Argument | Meaning |
|---|---|
| `folder` | the folder of the library, `simplibs-<name>`; default: the current folder |
| `-y`, `--yes` | do not ask for confirmation |
| `--dry-run` | only list what would be made; write nothing, and ask nothing |
| `--force` | overwrite every file that exists, the README, `pyproject.toml` and `CHANGELOG.md` too; without it they are skipped. Without `--yes` it first lists the files it would overwrite and asks about them |

**Exit code:** `0` when the files were made (or listed); `1` when the question was answered with no, and for an
error such as a wrong name.

**What it does, in the order the person sees it:** the names first, so that a wrong folder name is noticed before
any question; then the question, so that nothing is written on a mistake; then the work and the report.

```text
$ simplibs-guide new simplibs-text --dry-run
Library folder: /work/simplibs-text
  NAME    text
  IMPORT  text
  UPPER   TEXT
  would make folder   docs
  would make folder   __DOC__/_tools
  would create        .gitignore
  would create        .gitattributes
  would create        LICENSE
  ...
  would create        __DOC__/_tools/_create_bare_batch.py
Dry run, nothing was written: 17 files would be created, 0 would be overwritten, 0 would be skipped.
```

The same without `--dry-run` asks `Make the files of the library here? [y/N]`. After the work it prints what to do
next: a line about the files that were skipped (when there are some and `--force` is not given) and a line that
sends the author to `simplibs-guide check`, which lists every marker of the templates that is still left.

```text
$ simplibs-guide new simplibs-text < /dev/null
Library folder: /work/simplibs-text
  NAME    text
  IMPORT  text
  UPPER   TEXT
Make the files of the library here? [y/N] Nothing was written. Use --yes to skip the question.
```

> 💡 With `--dry-run` the verbs change in the lines and in the counts (`would create`, `17 files would be created`), so a preview cannot be taken for the real run.

**With `--force`** the question names the files: a preview lists those that would be overwritten, and the question counts them (`Overwrite 17 existing files?`). `--force` replaces every file that exists, in an old library too, so it is meant for a folder where that is wanted.

**To restore one file** of an existing library, delete it and run `new` again without `--force`: it makes only what is missing. The same refreshes a file that is out of date (a tool of `__DOC__/_tools/`, for example): delete it first.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The names come from the folder; a bad name stops here, before anything is shown or asked
root = Path(arguments.folder).resolve()
tokens = derive_name_tokens(root.name)

# 2. Show what the generator understood
print(f"Library folder: {root}")
print(f"  NAME    {tokens['NAME']}")
print(f"  IMPORT  {tokens['IMPORT']}")
print(f"  UPPER   {tokens['UPPER']}")

# 3. Ask, unless the answer is not needed: `--yes` says it, `--dry-run` writes nothing
if not (arguments.yes or arguments.dry_run):
    question = "Make the files of the library here?"
    if arguments.force:
        # `--force` replaces what exists, so the question names the files: a preview says which ones
        preview = scaffold_library(root, force=True, dry_run=True)
        count = len(preview["overwritten"])
        if count:
            print("These existing files would be overwritten:")
            print(*(f"  {path}" for path in preview["overwritten"]), sep="\n")
            question = f"Overwrite {count} existing file{'' if count == 1 else 's'}?"
    if not ask_for_confirmation(question):
        print("Nothing was written. Use --yes to skip the question.")
        return 1

# 4. Make the files, or only list them, and print the report
report = scaffold_library(root, force=arguments.force, dry_run=arguments.dry_run)
print(*format_scaffold_report(report, dry_run=arguments.dry_run), sep="\n")

# 5. What to do next, or how to overwrite what was skipped
if report["skipped"] and not arguments.force:
    print("Files that exist were left as they are; --force overwrites them.")
if not arguments.dry_run and (report["created"] or report["overwritten"]):
    print("Next: run `simplibs-guide check`; it lists every TODO(simplibs) that is still left.")

return 0
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `check`

Lists what is not ready for the upload in a library folder, then what only a person can answer. It changes nothing.

```text
simplibs-guide check [folder]
```

| Argument | Meaning |
|---|---|
| `folder` | the folder of the library; default: the current folder |

**Exit code:** `0` when nothing was found, `1` when there are findings (so that a script can stop on them) and for an
error such as a folder that does not exist.

The author can leave files out of the four searches for something left by rules in `pyproject.toml`, each with a
reason; see [the rules of the author](logic/README_GUIDE_CHECK_LIBRARY.md#the-rules-of-the-author).

```text
$ simplibs-guide check simplibs-text
Checking: /work/simplibs-text
Found 9 problems:
  todo-left:CHANGELOG.md
      10 x `TODO(simplibs)`, the first on line 1: '<!-- TODO(simplibs): TEMPLATE of CHANGELOG.md. Fill in every'
  todo-left:README.md
      1 x `TODO(simplibs)`, the first on line 1: '<!-- TODO(simplibs): TEMPLATE of a main README (README.md). '
  ...

To check by hand:
  [ ] The CHANGELOG section of the version has a real date; a first release also has the five fixed sections.
  ...
```

The list *To check by hand* is printed **every time**, with or without findings, because a clean result of the tool
is not the whole checklist ([`MANUAL_CHECKS`](logic/README_GUIDE_CHECK_LIBRARY.md#manual_checks)). A folder with nothing
found prints `No problems found.` before it.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. Check the folder; nothing is changed on the disk
root = Path(arguments.folder).resolve()
print(f"Checking: {root}")
findings = check_library(root)

# 2. The findings, then the points that no tool can answer; they are printed even when nothing was found
print(*format_findings(findings), sep="\n")
print("\nTo check by hand:")
print(*(f"  [ ] {point}" for point in MANUAL_CHECKS), sep="\n")

return 1 if findings else 0
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `zip`

Packs a folder into a zip, without what git leaves out. The paths in the zip start in the folder itself.

```text
simplibs-guide zip [folder] [-o OUTPUT] [--dry-run]
```

| Argument | Meaning |
|---|---|
| `folder` | the folder to pack; default: the current folder |
| `-o`, `--output` | the zip to write; default: `<folder name>.zip` in the **current** folder |
| `--dry-run` | only list the files; write nothing |

**Exit code:** `0` when the zip was written (or the files were listed); `1` for an error such as a folder that does
not exist.

```text
$ simplibs-guide zip simplibs-text --dry-run
.gitattributes
.gitignore
CHANGELOG.md
LICENSE
...
tests/test_public_api.py

Dry run: 11 files would be packed into /work/simplibs-text.zip

$ simplibs-guide zip simplibs-text
Packed 11 files (13 KB) into /work/simplibs-text.zip
```

A zip of the same name is written again, without a question. What is left out is in
[the table of the archive package](logic/README_GUIDE_ARCHIVE_LIBRARY.md#what-a-zip-leaves-out).

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The paths of the arguments; no `--output` means the default place of the zip
folder = Path(arguments.folder).resolve()
output = Path(arguments.output).resolve() if arguments.output else None

# 2. Pack, or only list, and print the report
report = archive_folder(folder, output=output, dry_run=arguments.dry_run)
print(*format_archive_report(report, dry_run=arguments.dry_run), sep="\n")

return 0
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `create-files`

Makes the files of a batch: one text in which every file starts with a marker line. A file that exists is written
again; `--dry-run` shows which.

```text
simplibs-guide create-files <batch> [-C FOLDER] [--only FOLDER] [--dry-run]
```

| Argument | Meaning |
|---|---|
| `batch` | the batch file; it is required, and a relative path is taken from the current folder, not from `-C` |
| `-C`, `--folder` | the folder the files are made in; default: the current folder. It moves the files, not the batch |
| `--only` | allow only paths that start with this folder; repeat for more |
| `--dry-run` | only list what would be created or overwritten; write nothing |

**Exit code:** `0` when the files were made (or listed); `1` for an error such as a wrong path in the batch, and then
no file is written; `2` when the batch is not given.

```text
$ simplibs-guide create-files batch.txt -C out --dry-run
Would create: src/a.py
Would create: README.md

Dry run, nothing written: 2 files planned.

$ simplibs-guide create-files batch.txt -C out
Created: src/a.py
Created: README.md

Finished: 2 files processed.
```

The format of a batch is in [the batch package](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#the-format-of-a-batch).

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The paths of the arguments, both from where the command is run: `-C` moves the files, not the batch
folder = Path(arguments.folder).resolve()
batch = Path(arguments.batch).resolve()

# 2. Make the files, or only list them, and print the report
report = create_files(folder, batch, dry_run=arguments.dry_run, allowed_roots=tuple(arguments.only or ()))
print(*format_batch_report(report, dry_run=arguments.dry_run), sep="\n")

return 0
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `create-batch`

Packs the text files of a folder into one batch: every file under a marker line, without what git leaves out. It is the reverse of
`create-files`.

```text
simplibs-guide create-batch [folder] [-o OUTPUT] [--max-depth N] [--dry-run]
```

| Argument | Meaning |
|---|---|
| `folder` | the folder to pack; default: the current folder |
| `-o`, `--output` | the batch to write; default: `<folder name>_batch.txt` in the **current** folder |
| `--max-depth` | pack only files at most `N` folders deep (`0`: the files of the folder itself); default: any depth |
| `--dry-run` | only list the files; write nothing |

**Exit code:** `0` when the batch was written (or the files were listed); `1` for an error such as a folder that does not exist, a
depth below zero, a path of the batch that is a folder, or nothing left to pack.

```text
$ simplibs-guide create-batch simplibs-text --dry-run
README.md
src/simplibs/text/__init__.py
src/simplibs/text/shout.py
tests/test_a.py
Left out: logo.png (not UTF-8 text)

Dry run: 4 files would be packed into /work/simplibs-text_batch.txt, 1 left out

$ simplibs-guide create-batch simplibs-text
Left out: logo.png (not UTF-8 text)
Packed 4 files (1 KB) into /work/simplibs-text_batch.txt, 1 left out

$ simplibs-guide create-batch simplibs-text --max-depth 0 --dry-run
README.md
Left out: logo.png (not UTF-8 text)

Dry run: 1 file would be packed into /work/simplibs-text_batch.txt, 1 left out
```

A batch of the same name is written again, without a question. A file that is left out is always named with its reason, and the
last line is always the summary ([the note on what is left out](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#a-note-on-what-is-left-out-and-that-it-is-said)).

> 💡 The closing line counts in words: `1 file`, `2 files`, as in the summary of `new`.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The paths of the arguments; no `--output` means the default place of the batch
folder = Path(arguments.folder).resolve()
output = Path(arguments.output).resolve() if arguments.output else None

# 2. Pack, or only list, and print the report
report = create_batch(folder, output=output, dry_run=arguments.dry_run, max_depth=arguments.max_depth)
print(*format_batch_build_report(report, dry_run=arguments.dry_run), sep="\n")

return 0
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `create-bare-batch`

Packs the Python code of a folder into one batch, without comment lines, docstrings and the block `_DESIGN_NOTES`. The text is for
**reading**, for example by an assistant, and not for making files from: use `create-batch` for that.

```text
simplibs-guide create-bare-batch [folder] [-o OUTPUT] [--max-depth N] [--dry-run]
```

The arguments are those of [`create-batch`](#create-batch); only the default of `--output` differs: `<folder name>_bare_batch.txt`
in the **current** folder. Only the `.py` files are packed. The exit codes are the same.

```text
$ simplibs-guide create-bare-batch simplibs-text --dry-run
src/simplibs/text/__init__.py
src/simplibs/text/shout.py
tests/test_a.py

Dry run: 3 files would be packed into /work/simplibs-text_bare_batch.txt

$ simplibs-guide create-bare-batch simplibs-text
Packed 3 files (1 KB) into /work/simplibs-text_bare_batch.txt
```

What is removed and what stays is in [the note on the bare batch](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#a-note-on-the-bare-batch). A `.py` file
that cannot be parsed is left out and named, as in `create-batch`.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The paths of the arguments; no `--output` means the default place of the batch
folder = Path(arguments.folder).resolve()
output = Path(arguments.output).resolve() if arguments.output else None

# 2. Pack, or only list, and print the report
report = create_bare_batch(folder, output=output, dry_run=arguments.dry_run, max_depth=arguments.max_depth)
print(*format_batch_build_report(report, dry_run=arguments.dry_run), sep="\n")

return 0
```

</details>

[▲ Back to top](#-table-of-contents)

---

### How the arguments and the lines are made

The small parts behind the commands. They are not exported.

| Part | What it does |
|---|---|
| `build_parser` | the one place for the names of the commands and their options, with their help; every command sets `handler`, so `run_cli` needs no list of commands |
| `ask_for_confirmation` | one yes or no question; a closed input (a pipe, a script) counts as no |
| `format_scaffold_report` | the lines of `new`: one per path and the counts |
| `format_findings` | the lines of `check`: the count, then the id and the message of every finding, the id first so it can be copied |
| `format_archive_report` | the lines of `zip` |
| `format_batch_report` | the lines of `create-files`: one per file, in the order of the batch |
| `format_batch_build_report` | the lines of `create-batch` and `create-bare-batch`: the files that were left out with the reason, then the closing line with the count (and the size, when written) |
| `silence_closed_stdout` | points the output at the null device after the reader of a pipe has closed it |

A new command is one `add_parser` block in `build_parser`, one `handler` and the function that runs it.

<details>
<summary>🔍 Under the hood: <code>build_parser</code></summary>

```python
# 1. The program and its commands; a command is required
parser = argparse.ArgumentParser(
    prog="simplibs-guide",
    description="Tools for building a library of the simplibs system.",
)
commands = parser.add_subparsers(dest="command", required=True, metavar="command")

# 2. `new`: the files of a new library, named by its folder
new = commands.add_parser(
    "new",
    help="make the files of a new library in a folder",
    description=(
        "Make the files of a new library in a folder. The name of the library is the name of the folder "
        "(simplibs-<name>); existing files are skipped unless --force is given."
    ),
)
new.add_argument("folder", nargs="?", default=".", help="the folder of the library (default: the current folder)")
new.add_argument("-y", "--yes", action="store_true", help="do not ask for confirmation")
new.add_argument("--dry-run", action="store_true", help="only list what would be made; write nothing")
new.add_argument("--force", action="store_true", help="overwrite every file that exists, README.md, pyproject.toml and CHANGELOG.md too; asks first unless --yes is given")
new.set_defaults(handler=run_new_command)

# 3. `check`: what is not ready for the upload; it changes nothing
check = commands.add_parser(
    "check",
    help="list what is not ready for the upload in a library folder",
    description="Check a library folder against the templates and the facts of the checklist. Nothing is changed.",
)
check.add_argument("folder", nargs="?", default=".", help="the folder of the library (default: the current folder)")
check.set_defaults(handler=run_check_command)

# 4. `zip`: a folder packed into a zip, without what git leaves out
zip_command = commands.add_parser(
    "zip",
    help="pack a folder into a zip, without what git leaves out",
    description=(
        "Pack a folder into a zip, without what git leaves out. The paths in the zip start in the folder itself. "
        "The zip is named after the folder and put in the current folder, unless --output says another one."
    ),
)
zip_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
zip_command.add_argument("-o", "--output", help="the zip to write (default: <folder name>.zip in the current folder)")
zip_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
zip_command.set_defaults(handler=run_zip_command)

# 5. `create-files`: the files of a batch, made in a folder
create_files_command = commands.add_parser(
    "create-files",
    help="make the files of a batch: one text, the files split by lines `# >>> path`",
    description=(
        "Make the files of a batch: one text in which every file starts with a line `# >>> relative/path`. "
        "The files are made in the current folder, and a relative path of the batch is taken from there too. "
        "Files that exist are written again; --dry-run shows which."
    ),
)
create_files_command.add_argument("batch", help="the batch file")
create_files_command.add_argument("-C", "--folder", default=".", help="the folder the files are made in (default: the current folder); the batch is still taken from the current folder")
create_files_command.add_argument("--only", action="append", metavar="FOLDER", help="allow only paths that start with this folder; repeat for more")
create_files_command.add_argument("--dry-run", action="store_true", help="only list what would be created or overwritten; write nothing")
create_files_command.set_defaults(handler=run_create_files_command)

# 6. `create-batch`: the text files of a folder, packed into one batch (the reverse of `create-files`)
create_batch_command = commands.add_parser(
    "create-batch",
    help="pack the text files of a folder into one batch: the reverse of `create-files`",
    description=(
        "Pack the text files of a folder into one batch: every file under a line `# >>> relative/path`, without what git leaves out. "
        "Files that are not UTF-8 text, or that have a line starting with the marker, are left out and listed. "
        "The batch is named <folder name>_batch.txt and put in the current folder, unless --output says another one."
    ),
)
create_batch_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
create_batch_command.add_argument("-o", "--output", help="the batch to write (default: <folder name>_batch.txt in the current folder)")
create_batch_command.add_argument("--max-depth", type=int, metavar="N", help="pack only files at most N folders deep (0: the files of the folder itself; default: any depth)")
create_batch_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
create_batch_command.set_defaults(handler=run_create_batch_command)

# 7. `create-bare-batch`: the Python code of a folder without its words, in one batch (lossy, to read)
create_bare_batch_command = commands.add_parser(
    "create-bare-batch",
    help="pack the Python code of a folder into one batch, without comments, docstrings and design notes",
    description=(
        "Pack the .py files of a folder into one batch, each under a line `# >>> relative/path`, without comment lines, docstrings and the block _DESIGN_NOTES. "
        "The text is for reading (for example by an AI), not for making files from. Files that cannot be parsed are left out and listed. "
        "The batch is named <folder name>_bare_batch.txt and put in the current folder, unless --output says another one."
    ),
)
create_bare_batch_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
create_bare_batch_command.add_argument("-o", "--output", help="the batch to write (default: <folder name>_bare_batch.txt in the current folder)")
create_bare_batch_command.add_argument("--max-depth", type=int, metavar="N", help="pack only files at most N folders deep (0: the files of the folder itself; default: any depth)")
create_bare_batch_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
create_bare_batch_command.set_defaults(handler=run_create_bare_batch_command)

return parser
```

</details>

<details>
<summary>🔍 Under the hood: <code>ask_for_confirmation</code></summary>

```python
# 1. A closed input (a pipe, a script) cannot answer, which counts as no
try:
    answer = input(f"{question} [y/N] ")
except EOFError:
    return False

# 2. Only a clear yes is a yes
return answer.strip().lower() in {"y", "yes"}
```

</details>

<details>
<summary>🔍 Under the hood: the five functions that print</summary>

`format_scaffold_report`:

```python
# 1. The words of the lines: what was done, or what would be
if dry_run:
    labels = ("would make folder", "would create", "would overwrite", "would skip (exists)")
else:
    labels = ("folder made", "created", "overwritten", "skipped (exists)")

# 2. One line per path, in the order: folders, created, overwritten, skipped
lines = []
for label, key in zip(labels, ("folders", "created", "overwritten", "skipped")):
    lines.extend(f"  {label:<20}{path}" for path in report[key])

# 3. The counts ("1 file created", "2 files created")
made = len(report["created"])
files = "1 file" if made == 1 else f"{made} files"
would = "would be " if dry_run else ""
counts = (
    f"{files} {would}created, {len(report['overwritten'])} {would}overwritten, {len(report['skipped'])} {would}skipped"
)
lines.append(("Dry run, nothing was written: " if dry_run else "Done: ") + counts + ".")

return lines
```

`format_findings`:

```python
# 1. Nothing found has one short sentence
if not findings:
    return ["No problems found."]

# 2. The count, then the id and the message of every finding
lines = [f"Found {len(findings)} problem{'s' if len(findings) != 1 else ''}:"]
for finding in findings:
    lines.append(f"  {finding['id']}")
    lines.append(f"      {finding['message']}")

return lines
```

`format_archive_report`:

```python
# 1. The count in words ("1 file", "2 files"); a preview lists the paths and says where the zip would be written
count = len(report["files"])
files = "1 file" if count == 1 else f"{count} files"
if dry_run:
    return [*report["files"], "", f"Dry run: {files} would be packed into {report['output']}"]

# 2. The real run is one line
return [f"Packed {files} ({report['size_kb']} KB) into {report['output']}"]
```

`format_batch_report`:

```python
# 1. The words of the lines: what was done, or what would be
created, overwritten = ("Would create", "Would overwrite") if dry_run else ("Created", "Overwritten")

# 2. One line per file, in the order of the batch
existing = set(report["overwritten"])
lines = [f"{overwritten if path in existing else created}: {path}" for path in report["files"]]

# 3. The closing line
count = len(report["files"])
files = "1 file" if count == 1 else f"{count} files"
lines.append("")
lines.append(f"Dry run, nothing written: {files} planned." if dry_run else f"Finished: {files} processed.")

return lines
```

`format_batch_build_report`:

```python
# 1. The files that were left out, one line each with the reason, and the count for the closing line
left_out = [f"Left out: {path} ({reason})" for path, reason in report["skipped"].items()]
count = len(report["files"])
files = "1 file" if count == 1 else f"{count} files"
tail = f", {len(left_out)} left out" if left_out else ""

# 2. A preview lists the paths and says where the batch would be written
if dry_run:
    return [*report["files"], *left_out, "", f"Dry run: {files} would be packed into {report['output']}{tail}"]

# 3. The real run: what was left out, then one line with the count and the size
return [*left_out, f"Packed {files} ({report['size_kb']} KB) into {report['output']}{tail}"]
```

`silence_closed_stdout`:

```python
# 1. Without this Python writes `Exception ignored ... BrokenPipeError` once more, when it flushes the closed pipe at exit
with contextlib.suppress(OSError, ValueError):
    null = os.open(os.devnull, os.O_WRONLY)
    try:
        os.dup2(null, sys.stdout.fileno())
    finally:
        os.close(null)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

The package has no error of its own. A `GuideError` raised by a command is printed to the **error output** as it is,
with its advice, and the exit code is `1`:

```text
$ simplibs-guide create-files nobatch.txt
GUIDE_BATCH_MISSING_ERROR: The batch file does not exist.
  value:      '/work/nobatch.txt'
  expected:   a text file whose files start with lines `# >>> relative/path`
  how to fix:
    - Check the name of the batch and the folder you run the command from: a relative name is taken from there.
    - Give the batch as the argument: `simplibs-guide create-files <batch>`.
```

All the errors a command can print are in [the table of all errors](README_GUIDE_EXCEPTIONS.md#all-the-errors-of-the-library).

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../README.md#️-cli--the-command-simplibs-guide)

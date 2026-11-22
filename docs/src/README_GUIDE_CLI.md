# ⌨️ `guide/cli` — The Four Commands

**The command line of the library: `new`, `check`, `zip` and `create-files`.**

The `cli` package is the command `simplibs-guide`. Each command reads its arguments, calls the package `logic/` and
prints; none holds logic of its own. The package exports one function, `run_cli`, which parses the arguments, runs
the command, prints an error with its advice and returns the exit code.

```text
$ simplibs-guide new simplibs-text --yes
$ simplibs-guide check simplibs-text
$ simplibs-guide zip simplibs-text
$ simplibs-guide create-files batch.txt -C simplibs-text
```

The same commands run as `python -m simplibs.guide <command>`, for an environment where the script folder is not on
the path.

| Command | What it does | Asks? | Changes the disk? | Works through |
|---|---|---|---|---|
| [`new`](#new) | makes the files of a new library in a folder | yes (`--yes` skips it) | yes | [scaffold](logic/README_GUIDE_SCAFFOLD.md) |
| [`check`](#check) | lists what is not ready for the upload | no | no | [check](logic/README_GUIDE_CHECK.md) |
| [`zip`](#zip) | packs a folder into a zip | no | one new zip | [archive](logic/README_GUIDE_ARCHIVE.md) |
| [`create-files`](#create-files) | makes the files of a batch | no | yes | [batch](logic/README_GUIDE_BATCH.md) |

## A note on the exit codes

`run_cli` is the only function that turns errors into exit codes, so that the commands can raise and return plainly
and a test can call a command without a process.

| Code | When |
|---|---|
| `0` | the command did its work (`check`: found nothing) |
| `1` | a `GuideError` (printed to the error output with its advice); a question answered with no; `check` found something |
| `2` | a wrong usage: no command, an unknown option (from `argparse`) |
| `130` | Ctrl+C: `Cancelled.` is printed |

`--help` ends with `0`.

## A note on the one question

Only `new` asks, and the default is **no**: an empty line, a typo or a script without a terminal does not start the
writing. `--yes` is the way for a script. The other commands do not ask: `zip` writes one new file, and a batch is
written by the author for this very folder (`--dry-run` shows what it would do).

## A note on the text

The text of the commands is plain ASCII, so that it prints the same in every console, also on Windows. The words of
`zip` and `create-files` are the words of the scripts `_create_code_zip.py` and `_create_files.py` of a library, so a
person who knows one knows the other.

---

## 🧭 Table of Contents

* [`run_cli`](#run_cli)
* [`new`](#new)
* [`check`](#check)
* [`zip`](#zip)
* [`create-files`](#create-files)
* [How the arguments and the lines are made](#how-the-arguments-and-the-lines-are-made)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#@@A:cli@@)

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
| `--force` | overwrite the files that exist; without it they are skipped |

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
  would create        __DOC__/_tools/_create_code_zip.py
Dry run, nothing was written: 14 files created, 0 overwritten, 0 skipped.
```

The same without `--dry-run` asks `Make the files of the library here? [y/N]`. After the work it prints what to do
next: a line about the files that were skipped (when there are some and `--force` is not given) and a line that
sends the author to search the files for the marker of the templates and fill them in.

```text
$ simplibs-guide new simplibs-text < /dev/null
Library folder: /work/simplibs-text
  NAME    text
  IMPORT  text
  UPPER   TEXT
Make the files of the library here? [y/N] Nothing was written. Use --yes to skip the question.
```

> 💡 With `--dry-run` the last line still says `14 files created`: the counts use the same words for the preview
> and for the real run.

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
    if not ask_for_confirmation("Make the files of the library here?"):
        print("Nothing was written. Use --yes to skip the question.")
        return 1

# 4. Make the files, or only list them, and print the report
report = scaffold_library(root, force=arguments.force, dry_run=arguments.dry_run)
print(*format_scaffold_report(report, dry_run=arguments.dry_run), sep="\n")

# 5. What to do next, or how to overwrite what was skipped
if report["skipped"] and not arguments.force:
    print("Files that exist were left as they are; --force overwrites them.")
if not arguments.dry_run and (report["created"] or report["overwritten"]):
    print("Next: search the files for TODO(simplibs) and fill them in.")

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
  [ ] The CHANGELOG section of the version has a real date and the five fixed sections.
  ...
```

The list *To check by hand* is printed **every time**, with or without findings, because a clean result of the tool
is not the whole checklist ([`MANUAL_CHECKS`](logic/README_GUIDE_CHECK.md#manual_checks)). A folder with nothing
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
[the table of the archive package](logic/README_GUIDE_ARCHIVE.md#what-a-zip-leaves-out).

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
simplibs-guide create-files [batch] [-C FOLDER] [--only FOLDER] [--dry-run]
```

| Argument | Meaning |
|---|---|
| `batch` | the batch file; default: `_create_files_batch.txt` in the folder |
| `-C`, `--folder` | the folder the files are made in; default: the current folder |
| `--only` | allow only paths that start with this folder; repeat for more |
| `--dry-run` | only list what would be created or overwritten; write nothing |

**Exit code:** `0` when the files were made (or listed); `1` for an error such as a wrong path in the batch, and then
no file is written.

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

The format of a batch is in [the batch package](logic/README_GUIDE_BATCH.md#the-format-of-a-batch).

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. The paths of the arguments; no batch means the default one in the folder
folder = Path(arguments.folder).resolve()
batch = Path(arguments.batch).resolve() if arguments.batch else None

# 2. Make the files, or only list them, and print the report
report = create_files(folder, batch, dry_run=arguments.dry_run, allowed_roots=tuple(arguments.only or ()))
print(*format_batch_report(report, dry_run=arguments.dry_run), sep="\n")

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
new.add_argument("--force", action="store_true", help="overwrite the files that exist")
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
        "Files that exist are written again; --dry-run shows which. Without a batch the file "
        "_create_files_batch.txt in the folder is used."
    ),
)
create_files_command.add_argument("batch", nargs="?", help="the batch file (default: _create_files_batch.txt in the folder)")
create_files_command.add_argument("-C", "--folder", default=".", help="the folder the files are made in (default: the current folder)")
create_files_command.add_argument("--only", action="append", metavar="FOLDER", help="allow only paths that start with this folder; repeat for more")
create_files_command.add_argument("--dry-run", action="store_true", help="only list what would be created or overwritten; write nothing")
create_files_command.set_defaults(handler=run_create_files_command)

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
<summary>🔍 Under the hood: the four functions that print</summary>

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

# 3. The counts
counts = f"{len(report['created'])} files created, {len(report['overwritten'])} overwritten, {len(report['skipped'])} skipped"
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
# 1. A preview lists the paths and says where the zip would be written
if dry_run:
    return [*report["files"], "", f"Dry run: {len(report['files'])} files would be packed into {report['output']}"]

# 2. The real run is one line
return [f"Packed {len(report['files'])} files ({report['size_kb']} KB) into {report['output']}"]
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
lines.append("")
lines.append(f"Dry run, nothing written: {count} files planned." if dry_run else f"Finished: {count} files processed.")

return lines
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
    - Check the name and the folder; without a name the command looks for `_create_files_batch.txt` in the folder.
    - Give the batch as the argument: `simplibs-guide create-files <batch>`.
```

All the errors a command can print are in [the table of all errors](README_GUIDE_ERRORS.md#all-the-errors-of-the-library).

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../README.md#@@A:cli@@)

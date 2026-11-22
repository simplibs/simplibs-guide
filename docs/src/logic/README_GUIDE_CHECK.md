# 🔍 `guide/logic/check` — What Is Not Ready for the Upload

**A library folder in, a list of what is not ready out. It only reads and reports.**

The `check` package looks at the folder of a library and lists what stands between it and the upload: a file of the
skeleton that is missing or changed, something the templates left for the author, and a fact that two files say
differently. It never changes a file. The command [`simplibs-guide check`](@@A:cli@@) runs it and prints the list.
The package holds one function, the type of its answer and the list of what no tool can check.

```python
from pathlib import Path
from simplibs.guide import check_library

[finding["id"] for finding in check_library(Path("simplibs-text"))][:2]
# -> ['todo-left:CHANGELOG.md', 'todo-left:README.md']
```

Every block of examples below starts from a library made just before by
`scaffold_library(Path("simplibs-text"), year=2026)`: the skeleton, not yet filled in.

## A note on what a check is

One check is **one function** that returns a list of findings. `check_library` runs all ten in a fixed order and
joins the lists, so the findings come in the order of the checks and, inside a check, of the paths. An empty list
means that no check found anything.

## A note on the id of a finding

The id is `<check>:<path>` (`missing-file:README.md`). It holds no number and no text of the message, so the same
problem has the same id in every run: two lists can be compared, and a test names the problem it expects.

## A note on a clean result

A clean list is **not** the whole checklist. Some points no tool can answer (a real date, a green CI, the content of
the wheel, a secret in the history); they are in [`MANUAL_CHECKS`](#manual_checks), and the command prints them after
every check, with or without findings. A point leaves that list when a check starts to answer it.

## A note on known limits

* **No exceptions.** What the author decides to leave stays in the list. A way to mark a deviation that was meant is
  an [open question](../../structure/README_GUIDE_STRUCTURE.md#9-open-questions) of the structure guide.
* **The searches for a token and for the `TODO` marker read every text file,** also a guide, a template or a test
  that writes them on purpose. A library that explains them (this one) therefore always has findings of these two.
* **A pattern, not a parser.** The Python versions are read by six small patterns, and a place written in a shape the
  pattern does not know is simply not compared. A tag that is not on the list of known HTML tags is taken for a
  placeholder; the finding then asks the author to look.

---

## 🧭 Table of Contents

* [`check_library`](#check_library)
* [`Finding`](#finding)
* [`MANUAL_CHECKS`](#manual_checks)
* [The ten checks](#the-ten-checks)
* [What the checks read](#what-the-checks-read)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#@@A:check@@)

---

### `check_library`

Runs every check on the folder of a library.

**Parameters:**
* `folder` (*Path*): The folder of the library (`.` for the current one). Its name must be `simplibs-<name>`: the
  skeleton the checks compare with is made from it.
* `templates_root` (*Path | None*, keyword-only, default `None`): The folder with `MANIFEST.toml` and the
  templates; `None` means those of the installed package.

**Returns:**
* `list[Finding]`: The findings, in the order of the checks and, inside a check, of the paths; empty when nothing is
  wrong.

**Raises:**
* `GuideError` (`GUIDE_CHECK_FOLDER_MISSING_ERROR`): The folder does not exist or is not a folder.
* `GuideError`: The name of the folder is not valid, or the templates are broken (the errors of
  [`derive_name_tokens`](README_GUIDE_NAMES.md#errors-of-this-package) and of the manifest, in
  [the table of all errors](@@A:errors@@)).

**Example usage:**
```python
findings = check_library(Path("simplibs-text"))
len(findings)                                               # -> 9
sorted({finding["check"] for finding in findings})          # -> ['comment-left', 'placeholder-left', 'todo-left']
Path("simplibs-text/CHANGELOG.md").unlink()
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["check"] == "missing-file"]
# -> ['missing-file:CHANGELOG.md']
check_library(Path("nope"))                                 # -> raises: the folder does not exist
```

**Why everything is read once.** The skeleton (what the folder should hold) and the texts of the folder are built
here once and handed to the checks, so no check reads the disk on its own.

**Why the current year is enough.** `plan_scaffold` is given the current year, but the checks compare only the
files of the kinds `copy` and `empty`, which do not depend on it. The year of `LICENSE` has its own check.

**Under the hood:**
```python
# 1. The folder must exist; its name gives the tokens of the templates
root = folder.resolve()
validate_library_folder_exists(root)

# 2. What the skeleton should hold: the content of every file and its kind (`plan_scaffold` and the manifest list them in the same order)
plan = plan_scaffold(root.name, date.today().year, templates_root)
kinds = dict(zip(plan["files"], (entry["kind"] for entry in load_manifest(templates_root)["templates"])))

# 3. The text files of the folder, read once for all the checks
texts = read_repository_texts(root)

# 4. The checks, each one function
return [
    *check_files_exist(root, plan["files"]),
    *check_files_match_template(root, plan["files"], kinds),
    *check_namespace_has_no_init(root),
    *check_no_tokens_left(texts),
    *check_no_todo_left(texts),
    *check_no_comments_left(texts),
    *check_no_placeholders_left(texts),
    *check_version_agrees(texts),
    *check_python_agrees(texts),
    *check_license_year_agrees(texts),
]
```

[▲ Back to top](#-table-of-contents)

---

### `Finding`

One problem that a check found. A `TypedDict`, so it is a plain `dict` at run time.

| Attribute | Type | Description |
|---|---|---|
| `id` | `str` | The name of the check and the path, `missing-file:README.md`; the same problem has the same id in every run. |
| `check` | `str` | The name of the check, `missing-file`. |
| `path` | `str` | The file the problem is in, relative to the library folder, written with `/`. |
| `message` | `str` | One sentence that says what is wrong. |

**Example usage:**
```python
first = check_library(Path("simplibs-text"))[0]
first["id"]                                                 # -> 'todo-left:CHANGELOG.md'
first["check"]                                              # -> 'todo-left'
first["path"]                                               # -> 'CHANGELOG.md'
```

**Under the hood:**
```python
class Finding(TypedDict):
    id: str
    check: str
    path: str
    message: str
```

and the one place where it is made, so that every check gives it the same keys:

```python
# 1. The id is the check and the path, so it is the same in every run
return {"id": f"{check}:{path}", "check": check, "path": path, "message": message}
```

[▲ Back to top](#-table-of-contents)

---

### `MANUAL_CHECKS`

The points of the upload checklist that no tool can answer. Not a function, and not in `__all__` of the root: the
command prints it, and a caller who wants it takes it from `simplibs.guide.logic.check`.

**Type:** `tuple[str, ...]` (a `Final`). **Holds:** six points.

| # | The point |
|---|---|
| 1 | the CHANGELOG section of the version has a real date and the five fixed sections |
| 2 | the tests pass with the floor met, and the CI is green in all its jobs |
| 3 | `dist/`, `build/` and `*.egg-info/` were deleted before the build, and the wheel contains `py.typed` |
| 4 | the rows of the table of facts that no check covers agree: the dependencies, the error names, the public names, the helper READMEs, the tests badge |
| 5 | the repository holds only the ten items; the working files are in `__DOC__/` or under names that `.gitignore` leaves out |
| 6 | no secret (token, recovery code, password) lies anywhere in the folder |

<details>
<summary>🔍 Under the hood</summary>

```python
MANUAL_CHECKS: Final[tuple[str, ...]] = (
    "The CHANGELOG section of the version has a real date and the five fixed sections.",
    "The tests pass here with the floor met (python -m pytest --cov --cov-report=term-missing), and the CI is green in all its jobs.",
    "dist/, build/ and *.egg-info/ were deleted before the build, and the wheel contains py.typed (python -m build, then python -m zipfile -l dist/*.whl).",
    "The rows of the table in chapter 7 of the structure guide that no check covers agree: the dependencies, the error names, the public names, the helper READMEs, the tests badge.",
    "The repository holds only the ten items; the working files are in __DOC__/ or under names that .gitignore leaves out.",
    "No secret (token, recovery code, password) lies anywhere in the folder.",
)
```

</details>

> 💡 The wording of a point is the text the command prints; the table above is a shortened form of it.

[▲ Back to top](#-table-of-contents)

---

### The ten checks

In the order `check_library` runs them. The functions are not exported; the table says what each one finds, so that
a finding can be traced to its rule.

| Id of the finding | Finds | Compares with | Reads |
|---|---|---|---|
| `missing-file` | a file of the skeleton that is not there | the manifest (via the plan) | the paths; the working files are not required |
| `file-differs` | a `copy` or `empty` file that is not identical to its template | the template, byte for byte | the files of the kinds `copy` and `empty` |
| `namespace-init` | `src/simplibs/__init__.py` exists | nothing: it must not exist | the path |
| `token-left` | a token (capital letters between two `@@`) left in a file | nothing | **every** text file |
| `todo-left` | the marker `TODO` followed by `(simplibs)` left in a file | nothing | **every** text file |
| `comment-left` | `<!--` left in the README or the CHANGELOG | nothing | those two files |
| `placeholder-left` | a `<PLACEHOLDER>` left in the README or the CHANGELOG | nothing | those two files |
| `version-differs` | `version` in `pyproject.toml` is not the newest release of the CHANGELOG | the first heading `## [x.y.z]` | `pyproject.toml`, `CHANGELOG.md` |
| `python-differs` | the Python versions disagree | `requires-python` (the floor) | `pyproject.toml`, `tests.yml`, `README.md` |
| `license-year-differs` | the year of `LICENSE` is not the year of the newest release | the date of the first heading of the CHANGELOG | `LICENSE`, `CHANGELOG.md` |

**One finding per file.** The searches for something left (`token-left`, `todo-left`, `comment-left`,
`placeholder-left`) make one finding for each file that holds it, with the count and the first line. The list stays
short, and the message still says where to start.

**A place that is absent is not a problem here.** The three checks of facts say nothing when a file they need is
missing: that is the business of `missing-file`. Only a place that says a *different* number is a finding.

**A damaged file is a finding, not a crash.** `read_pyproject` gives `None` for text that is not TOML, and
`get_project_table` gives an empty table when `[project]` is not one.

**Example usage:**
```python
Path("simplibs-text/.gitignore").write_text("changed")
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["check"] == "file-differs"]
# -> ['file-differs:.gitignore']
Path("simplibs-text/src/simplibs/__init__.py").write_text("")
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["check"] == "namespace-init"]
# -> ['namespace-init:src/simplibs/__init__.py']
```

#### What the patterns look for

| Pattern | Finds |
|---|---|
| `TOKEN_LEFT_PATTERN` | capital letters between two `@@` |
| `TODO_PATTERN` | the marker `TODO` followed by `(simplibs)`; the word in brackets keeps the author's own `TODO` of another kind out |
| `COMMENT_PATTERN` | the start `<!--` of an HTML comment; one start is enough to say that the guidance of the template stayed |
| `PLACEHOLDER_PATTERN` | a word or words in angle brackets, without a slash, an attribute or a known HTML tag (the list is below the table) |
| `RELEASE_HEADING_PATTERN` | the heading `## [version] - date`; the date is optional, so a release not dated yet is still read |
| `LICENSE_YEAR_PATTERN` | the four digits after `Copyright (c) ` |
| `PYTHON_PATTERNS` | six places of a Python version: `floor`, `badge`, `requires`, `matrix`, `version`, `classifier` |

**The known HTML tags.** A tag whose name is on this list is left alone, with or without something after it (`<code example>`
reads as a tag with an attribute): `br`, `hr`, `p`, `b`, `i`, `u`, `em`, `strong`, `code`, `pre`, `kbd`, `sub`, `sup`, `details`,
`summary`, `div`, `span`, `center`, `img`, `table`, `thead`, `tbody`, `tfoot`, `tr`, `td`, `th`, `ul`, `ol`, `li`, `dl`, `dt`, `dd`,
`h1` to `h6`, `small`, `del`, `ins` and `blockquote`. A word that only *begins* like a tag (`<brand>`, `<paragraph>`) is still a
placeholder. Some tags are **not** on the list on purpose, because they are also words that stand as placeholders: `a`, `s`, `q`,
`source`, `caption`, `cite`, `mark` and `figure`. Another tag that a README needs is one more word in `PLACEHOLDER_PATTERN`
and in the list of the test.

<details>
<summary>🔍 Under the hood: the files and the leftovers</summary>

`check_files_exist`:

```python
# 1. The files of the repository that are not on the disk
return [
    make_finding("missing-file", target, "the file of the skeleton does not exist")
    for target in expected
    if not is_working_file(target) and not (root / target).is_file()
]
```

`check_files_match_template`:

```python
# 1. Only the files the author must not change; a missing file is the business of `check_files_exist`
findings = []
for target, content in expected.items():
    path = root / target
    if kinds[target] in ("copy", "empty") and not is_working_file(target) and path.is_file():
        if path.read_bytes() != content:
            findings.append(make_finding("file-differs", target, f"the file is not identical to its template (kind `{kinds[target]}`)"))

return findings
```

`check_namespace_has_no_init`:

```python
# 1. `src/simplibs/` is a namespace shared by every library of the system
if (root / "src" / "simplibs" / "__init__.py").exists():
    return [make_finding("namespace-init", "src/simplibs/__init__.py", "the file must not exist: `src/simplibs/` is a namespace shared by the libraries")]
return []
```

The loop that the four searches for something left share (`scan_texts`); `check_no_tokens_left` and
`check_no_todo_left` give it the whole folder, `check_no_comments_left` and `check_no_placeholders_left` only the
README and the CHANGELOG:

```python
# 1. One finding per file keeps the list short
findings = []
for path, text in texts.items():
    if paths is not None and path not in paths:
        continue
    matches = list(pattern.finditer(text))
    if matches:
        line = text.count("\n", 0, matches[0].start()) + 1
        first = text.split("\n")[line - 1].strip()[:60]
        findings.append(make_finding(check, path, f"{len(matches)} x {what}, the first on line {line}: {first!r}"))

return findings
```

> 💡 The line number is counted by the newline character, and the line that is shown is cut out by the same
> character. `splitlines` is not used: it also breaks at a form feed or a lone carriage return, and would show
> another line than the one that was counted.

</details>

<details>
<summary>🔍 Under the hood: the facts that must agree</summary>

`check_version_agrees`:

```python
# 1. Both files are needed; a missing one is the business of `check_files_exist`
if "pyproject.toml" not in texts or "CHANGELOG.md" not in texts:
    return []

# 2. The version of the package
data = read_pyproject(texts["pyproject.toml"])
if data is None:
    return [make_finding("version-differs", "pyproject.toml", "the file cannot be read as TOML")]
version = get_project_table(data).get("version")

# 3. The newest release is the first heading `## [x.y.z]`
heading = RELEASE_HEADING_PATTERN.search(texts["CHANGELOG.md"])
if heading is None:
    return [make_finding("version-differs", "CHANGELOG.md", "there is no release heading like `## [0.1.0] - 2026-01-31`")]
if heading.group(1) != version:
    return [make_finding("version-differs", "CHANGELOG.md", f"the newest release is {heading.group(1)!r}, but `version` in pyproject.toml is {version!r}")]

return []
```

`check_license_year_agrees`:

```python
# 1. Both files are needed
if "LICENSE" not in texts or "CHANGELOG.md" not in texts:
    return []

# 2. The year of the release; a heading without a date has none to compare
heading = RELEASE_HEADING_PATTERN.search(texts["CHANGELOG.md"])
if heading is None or heading.group(2) is None:
    return []

# 3. The year of the licence
licence = LICENSE_YEAR_PATTERN.search(texts["LICENSE"])
if licence is None:
    return [make_finding("license-year-differs", "LICENSE", "there is no line `Copyright (c) <year>`")]
if licence.group(1) != heading.group(2):
    return [make_finding("license-year-differs", "LICENSE", f"the year is {licence.group(1)}, but the newest release is dated {heading.group(2)}")]

return []
```

`check_python_agrees`:

```python
# 1. The floor decides: `requires-python`
data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
if data is None:
    return []
project = get_project_table(data)
floor_match = PYTHON_PATTERNS["floor"].search(str(project.get("requires-python", "")))
if floor_match is None:
    return [make_finding("python-differs", "pyproject.toml", "`requires-python` has no lowest version like `>=3.11`")]
floor = floor_match.group(1)

problems: dict[str, list[str]] = {}

# 2. The badge and the sentence in the README say the same floor
readme = texts.get("README.md", "")
for key, what in (("badge", "the Python badge"), ("requires", "the sentence `Requires Python`")):
    for found in PYTHON_PATTERNS[key].findall(readme):
        if found != floor:
            problems.setdefault("README.md", []).append(f"{what} says {found}+, `requires-python` says {floor}")

# 3. The matrix of the workflow starts at the floor, and the classifiers list every version of it
matrix_match = PYTHON_PATTERNS["matrix"].search(texts.get(".github/workflows/tests.yml", ""))
if matrix_match is not None:
    matrix = sorted(set(PYTHON_PATTERNS["version"].findall(matrix_match.group(1))), key=lambda text: tuple(map(int, text.split("."))))
    if matrix and matrix[0] != floor:
        problems.setdefault(".github/workflows/tests.yml", []).append(f"the lowest Python of the matrix is {matrix[0]}, `requires-python` says {floor}")
    classifiers = project.get("classifiers", [])
    listed = {found for entry in (classifiers if isinstance(classifiers, list) else []) for found in PYTHON_PATTERNS["classifier"].findall(str(entry))}
    for version in matrix:
        if version not in listed:
            problems.setdefault("pyproject.toml", []).append(f"the classifiers lack Python {version} of the matrix")

return [make_finding("python-differs", path, "; ".join(messages)) for path, messages in sorted(problems.items())]
```

</details>

**Example usage of the three checks of facts:**
```python
Path("simplibs-text/CHANGELOG.md").write_text("## [0.2.0] - 2027-01-31\n")
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["check"].endswith("-differs") and finding["check"] != "file-differs"]
# -> ['version-differs:CHANGELOG.md', 'license-year-differs:LICENSE']
```

[▲ Back to top](#-table-of-contents)

---

### What the checks read

The folder is read **once**, in a fixed order, so the findings come in the same order in every run.

| What is not read | Where | Why |
|---|---|---|
| `.git`, `.venv`, `venv`, `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `htmlcov`, `node_modules` | at any depth | not part of the repository: made by git, the editor, the tests and the tools |
| a folder that ends with `.egg-info` | at any depth | made by setuptools |
| `dist`, `build`, `__DOC__` | **the root only** | a library may have a package of that name (`simplibs-build` has `src/simplibs/build/`), and it is code |
| `_create_files*` in the root, and everything in `__DOC__/` | the working files | they serve the writing, not the reader; `.gitignore` leaves them out |
| a file that is not UTF-8 text | anywhere | an image or a compiled file has nothing to search |

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. Walk the folder without the folders that are not part of the repository
texts: dict[str, str] = {}
for folder, subfolders, names in os.walk(root):
    at_root = Path(folder) == root
    subfolders[:] = sorted(
        name for name in subfolders
        if name not in IGNORED_FOLDERS
        and not name.endswith(".egg-info")
        and not (at_root and name in IGNORED_ROOT_FOLDERS)
    )
    for name in sorted(names):
        path = Path(folder) / name
        relative = path.relative_to(root).as_posix()
        if is_working_file(relative):
            continue

        # 2. A file that is not text (an image, a compiled file) has nothing to search
        try:
            texts[relative] = path.read_bytes().decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue

return texts
```

```python
# 1. The two kinds of working files that the structure guide names
return target.startswith("_create_files") or target.startswith("__DOC__/")
```

</details>

> 💡 Only the two documents a reader meets first (`README.md` and `CHANGELOG.md`) are searched for comments and
> placeholders. In a source file, a guide or a template they are meant, and searching there would only make noise.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](@@A:errors@@); the name starts with `GUIDE_`. It is raised before anything is read, so
the message is about the path and not about a missing file inside it.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_CHECK_FOLDER_MISSING_ERROR` | `check_library` | the folder to check does not exist or is not a folder |

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. A path that is not a folder cannot be checked
if not folder.is_dir():
    raise_check_folder_missing_error(folder)
```

</details>

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#@@A:check@@)

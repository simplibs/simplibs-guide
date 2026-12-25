# 🔍 `guide/logic/check_library` — What Is Not Ready for the Upload

**A library folder in, a list of what is not ready out. It only reads and reports.**

The `check_library` package looks at the folder of a library and lists what stands between it and the upload: a file of the
skeleton that is missing or changed, something the templates left for the author, a fact that two files say
differently, and a link that leads nowhere. It never changes a file. The command [`simplibs-guide check`](../README_GUIDE_CLI.md) runs it and prints the list.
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

One check is **one function** that returns a list of findings. `check_library` runs all sixteen in a fixed order,
joins the lists and adds the findings of the rules that matched nothing, so the findings come in the order of the checks and, inside a check, of the paths. An empty list
means that no check found anything.

## A note on the id of a finding

The id is `<check>:<path>` (`missing-file:README.md`). It holds no number and no text of the message, so the same
problem has the same id in every run: two lists can be compared, and a test names the problem it expects.

## A note on a clean result

A clean list is **not** the whole checklist. Some points no tool can answer (a real date, a green CI, the content of
the wheel, a secret in the history); they are in [`MANUAL_CHECKS`](#manual_checks), and the command prints them after
every check, with or without findings. A point leaves that list when a check starts to answer it.

## A note on known limits

* **An exception is a rule with a reason.** What the author leaves out of the checks of a text (the four searches for something left, and the links) is
  written in `pyproject.toml`, each rule with its `reason`; [the rules of the author](#the-rules-of-the-author) say
  how. The checks of typing, coverage, keyword, legend and dependencies can be left out too. A deviation of the skeleton itself (a missing file, a file that differs from its template) cannot.
* **The searches for a token and for the `TODO` marker read every text file that no rule leaves out,** also a guide,
  a template or a test that writes them on purpose. A library that explains them (this one) therefore has rules for
  those folders.
* **A pattern, not a parser.** The Python versions are read by six small patterns, and a place written in a shape the
  pattern does not know is simply not compared. A tag that is not on the list of known HTML tags is taken for a
  placeholder; the finding then asks the author to look.

---

## 🧭 Table of Contents

* [`check_library`](#check_library)
* [`Finding`](#finding)
* [`MANUAL_CHECKS`](#manual_checks)
* [The sixteen checks](#the-sixteen-checks)
* [The rules of the author](#the-rules-of-the-author)
* [What the checks read](#what-the-checks-read)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#-logiccheck_library--list-what-is-not-ready)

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
* `GuideError` (`GUIDE_CHECK_IGNORE_INVALID_ERROR`): The rules of `[tool.simplibs-guide.check]` in `pyproject.toml`
  are not valid ([below](#the-rules-of-the-author)).
* `GuideError`: The name of the folder is not valid, or the templates are broken (the errors of
  [`derive_name_tokens`](README_GUIDE_DERIVE_LIBRARY_NAMES.md#errors-of-this-package) and of the manifest, in
  [the table of all errors](../README_GUIDE_EXCEPTIONS.md#all-the-errors-of-the-library)).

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

import_name = derive_name_tokens(root.name)["IMPORT"]

# 3. The files of the folder, and the text of those that are text, read once for all the checks
files = iter_repository_files(root)
texts = read_repository_texts(root)

# 4. The files that the author left out of a check, each rule with its reason and the checks it names (`pyproject.toml`)
rules = read_ignore_rules(texts)

# 5. The checks, each one function; those that search a text get the texts that the rules left them
return [
    *check_files_exist(root, plan["files"]),
    *check_files_match_template(root, plan["files"], kinds),
    *check_namespace_has_no_init(root),
    *check_no_tokens_left(apply_ignore_rules(texts, rules, "token-left")),
    *check_no_todo_left(apply_ignore_rules(texts, rules, "todo-left")),
    *check_no_comments_left(apply_ignore_rules(texts, rules, "comment-left")),
    *check_no_placeholders_left(apply_ignore_rules(texts, rules, "placeholder-left")),
    *check_version_agrees(texts),
    *check_python_agrees(texts),
    *check_license_year_agrees(texts),
    *check_typing_agrees(apply_ignore_rules(texts, rules, "typing-differs"), import_name),
    *check_coverage_agrees(apply_ignore_rules(texts, rules, "coverage-differs"), import_name),
    *check_keyword_present(apply_ignore_rules(texts, rules, "keyword-missing"), root.name),
    *check_legend_present(apply_ignore_rules(texts, rules, "legend-missing")),
    *check_dependencies_listed(apply_ignore_rules(texts, rules, "dependency-differs")),
    *check_links_resolve(apply_ignore_rules(texts, rules, "link-broken"), texts, files),
    *find_unused_ignore_rules(texts, rules),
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
| 1 | the CHANGELOG section of the version has a real date; a first release also has the five fixed sections |
| 2 | the tests pass with the floor met, and the CI is green in all its jobs |
| 3 | `dist/`, `build/` and `*.egg-info/` were deleted before the build, and the wheel contains `py.typed` |
| 4 | the rows of the table of facts that no check covers agree: the dependencies in the CHANGELOG, the error names, the public names, the helper READMEs, the tests badge |
| 5 | the repository holds only the ten items; the working files are in `__DOC__/` or under names that `.gitignore` leaves out |
| 6 | no secret (token, recovery code, password) lies anywhere in the folder |

<details>
<summary>🔍 Under the hood</summary>

```python
MANUAL_CHECKS: Final[tuple[str, ...]] = (
    "The CHANGELOG section of the version has a real date; a first release also has the five fixed sections.",
    "The tests pass here with the floor met (python -m pytest --cov --cov-report=term-missing), and the CI is green in all its jobs.",
    "dist/, build/ and *.egg-info/ were deleted before the build, and the wheel contains py.typed (python -m build, then python -m zipfile -l dist/*.whl).",
    "The rows of the table in chapter 7 of the structure guide that no check covers agree: the dependencies in the CHANGELOG, the error names, the public names, the helper READMEs, the tests badge.",
    "The repository holds only the ten items; the working files are in __DOC__/ or under names that .gitignore leaves out.",
    "No secret (token, recovery code, password) lies anywhere in the folder.",
)
```

</details>

> 💡 The wording of a point is the text the command prints; the table above is a shortened form of it.

[▲ Back to top](#-table-of-contents)

---

### The sixteen checks

In the order `check_library` runs them. The functions are not exported; the table says what each one finds, so that
a finding can be traced to its rule.

| Id of the finding | Finds | Compares with | Reads |
|---|---|---|---|
| `missing-file` | a file of the skeleton that is not there | the manifest (via the plan) | the paths; the working files are not required |
| `file-differs` | a `copy` or `empty` file that is not identical to its template | the template, byte for byte | the files of the kinds `copy` and `empty` |
| `namespace-init` | `src/simplibs/__init__.py` exists | nothing: it must not exist | the path |
| `token-left` | a token (capital letters between two `@@`) left in a file | nothing | **every** text file that no rule leaves out |
| `todo-left` | the marker `TODO` followed by `(simplibs)` left in a file | nothing | **every** text file that no rule leaves out |
| `comment-left` | `<!--` left in the README or the CHANGELOG | nothing | those two files, unless a rule leaves them out |
| `placeholder-left` | a `<PLACEHOLDER>` left in the README or the CHANGELOG | nothing | those two files, unless a rule leaves them out |
| `version-differs` | `version` in `pyproject.toml` is not the newest release of the CHANGELOG | the first heading `## [x.y.z]` | `pyproject.toml`, `CHANGELOG.md` |
| `python-differs` | the Python versions disagree | `requires-python` (the floor) | `pyproject.toml`, `tests.yml`, `README.md` |
| `license-year-differs` | the year of `LICENSE` is not the year of the first release | the date of the last heading of the CHANGELOG | `LICENSE`, `CHANGELOG.md` |
| `typing-differs` | the package is typed only in part | `py.typed`, `package-data`, the classifier `Typing :: Typed`: all or none | `pyproject.toml`, the paths |
| `coverage-differs` | the coverage measures another package, or `fail_under` is not 100 | the name of the folder | `pyproject.toml` |
| `keyword-missing` | the keywords lack the name of the library | the name of the folder | `pyproject.toml` |
| `legend-missing` | the CHANGELOG has no `## Legend` | nothing: it must be there | `CHANGELOG.md` |
| `dependency-differs` | *Installation* does not name a runtime dependency, or writes another lower bound | `dependencies` | `pyproject.toml`, `README.md` |
| `link-broken` | a Markdown link that leads to no file, no folder or no heading | the files and the headings of the folder | every `.md` file that no rule leaves out of this check; the targets in **all** the files |

**What a link may point to.** A file, a folder that has a file below it, or a heading of a Markdown file (the anchor that
GitHub gives it, `#-table-of-contents` for `🧭 Table of Contents`). An address outside the library (`https:`, `mailto:`), an empty
target and the anchor of a file that is not Markdown are not checked. What stands in a code block or a code span is not a link.
A target that still holds a placeholder of the skeleton (`@@A:cli@@`) is simply broken: that finds the places that wait for the
main README. The message names the reason: `the file does not exist`, `it leaves the library folder` or `the heading does not
exist in that file`.

**A finding that no check makes.** `ignore-unused` comes from [the rules of the author](#the-rules-of-the-author),
not from one of the sixteen functions, and it is the last in the list.

**One finding per file.** The searches for something left (`token-left`, `todo-left`, `comment-left`,
`placeholder-left`) make one finding for each file that holds it, with the count and the first line. The list stays
short, and the message still says where to start.

**A place that is absent is not a problem here.** The checks of facts say nothing when a file they need is
missing: that is the business of `missing-file`. Only a place that says something *different* is a finding.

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
Path("simplibs-text/docs/guide.md").write_text("see [the plan](plan.md#steps)\n")
[(finding["id"], finding["message"]) for finding in check_library(Path("simplibs-text")) if finding["check"] == "link-broken"]
# -> [('link-broken:docs/guide.md', "1 x broken link, the first on line 1: 'plan.md#steps' (the file does not exist)")]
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

# 2. The year of the first release, whose section is the last one; a heading without a date has none to compare
headings = list(RELEASE_HEADING_PATTERN.finditer(texts["CHANGELOG.md"]))
if not headings or headings[-1].group(2) is None:
    return []

# 3. The year of the licence
licence = LICENSE_YEAR_PATTERN.search(texts["LICENSE"])
if licence is None:
    return [make_finding("license-year-differs", "LICENSE", "there is no line `Copyright (c) <year>`")]
if licence.group(1) != headings[-1].group(2):
    return [make_finding("license-year-differs", "LICENSE", f"the year is {licence.group(1)}, but the first release is dated {headings[-1].group(2)}")]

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

<details>
<summary>🔍 Under the hood: the project file, the legend and the dependencies</summary>

`check_typing_agrees`:

```python
# 1. Without a readable `pyproject.toml` there is nothing to compare
data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
if data is None:
    return []

# 2. The three facts
listed = get_table(data, "tool", "setuptools", "package-data").get(f"simplibs.{import_name}", [])
classifiers = get_project_table(data).get("classifiers", [])
facts = {
    f"the file src/simplibs/{import_name}/py.typed": f"src/simplibs/{import_name}/py.typed" in texts,
    f"`py.typed` in the package-data of `simplibs.{import_name}`": isinstance(listed, list) and "py.typed" in listed,
    "the classifier `Typing :: Typed`": isinstance(classifiers, list) and "Typing :: Typed" in classifiers,
}

# 3. All or nothing
missing = [name for name, present in facts.items() if not present]
if not missing or len(missing) == len(facts):
    return []

return [make_finding("typing-differs", "pyproject.toml", f"the package is only half typed, missing: {', '.join(missing)}")]
```

`check_coverage_agrees`:

```python
# 1. Without a readable `pyproject.toml` there is nothing to compare
data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
if data is None:
    return []

problems = []

# 2. The measured package is this one; a copied file easily names another
source = get_table(data, "tool", "coverage", "run").get("source")
wanted = (f"simplibs.{import_name}", f"src/simplibs/{import_name}")
if not isinstance(source, list) or not set(wanted) & set(map(str, source)):
    problems.append(f"`[tool.coverage.run] source` does not name `simplibs.{import_name}`")

# 3. The floor
if get_table(data, "tool", "coverage", "report").get("fail_under") != 100:
    problems.append("`[tool.coverage.report] fail_under` is not 100")

return [make_finding("coverage-differs", "pyproject.toml", "; ".join(problems))] if problems else []
```

`check_keyword_present`:

```python
# 1. Without a readable `pyproject.toml` there is nothing to compare
data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
if data is None:
    return []

# 2. The keyword under which PyPI finds the library
keywords = get_project_table(data).get("keywords", [])
if isinstance(keywords, list) and library_name in keywords:
    return []

return [make_finding("keyword-missing", "pyproject.toml", f"`keywords` lack {library_name!r}")]
```

`check_legend_present`:

```python
# 1. A missing file is the business of `check_files_exist`
text = texts.get("CHANGELOG.md")
if text is None or any(line.strip() == "## Legend" for line in text.splitlines()):
    return []

return [make_finding("legend-missing", "CHANGELOG.md", "there is no section `## Legend`")]
```

`check_dependencies_listed`:

```python
# 1. Both files and the section are needed
data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
section = INSTALLATION_PATTERN.search(texts.get("README.md", ""))
if data is None or section is None:
    return []

# 2. Every dependency by its name; a bound only where the README writes one
dependencies = get_project_table(data).get("dependencies", [])
problems = []
for entry in dependencies if isinstance(dependencies, list) else []:
    parsed = DEPENDENCY_PATTERN.match(str(entry))
    if parsed is None:
        continue
    name, bound = parsed.group(1), parsed.group(2)
    if not re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", section.group(0)):
        problems.append(f"`{name}` is not named")
        continue
    written = re.findall(rf"(?<![\w-]){re.escape(name)}\s*>=\s*([\d.]*\d)", section.group(0))
    problems.extend(f"`{name}` says >={found}, `pyproject.toml` says >={bound}" for found in written if bound and found != bound)

return [make_finding("dependency-differs", "README.md", "in *Installation*: " + "; ".join(problems))] if problems else []
```

</details>

<details>
<summary>🔍 Under the hood: the links</summary>

`check_links_resolve`:

```python
# 1. What a link may point to: a file, a folder that has a file below it, or the folder itself
file_set = set(files)
folders = {""} | {"/".join(path.split("/")[:depth]) for path in file_set for depth in range(1, path.count("/") + 1)}
anchors: dict[str, set[str]] = {}

findings = []
for path, text in searched.items():
    if not path.endswith(".md"):
        continue

    broken: list[tuple[int, str, str]] = []
    for line, target in read_markdown_links(text):
        resolved = resolve_link(path, target)
        if resolved is None:
            continue
        destination, anchor = resolved

        # 2. The place must exist, and stay in the library
        reason = None
        if destination == ".." or destination.startswith("../"):
            reason = "it leaves the library folder"
        elif destination not in file_set and destination not in folders:
            reason = "the file does not exist"

        # 3. The heading must exist in a Markdown file that was read; the anchors of a file are read once
        elif anchor and destination in all_texts and destination.endswith(".md"):
            if destination not in anchors:
                anchors[destination] = read_heading_anchors(all_texts[destination])
            if anchor not in anchors[destination]:
                reason = "the heading does not exist in that file"

        if reason is not None:
            broken.append((line, target, reason))

    # 4. One finding per file keeps the list short; it says how many there are and where to start
    if broken:
        line, target, reason = broken[0]
        findings.append(make_finding("link-broken", path, f"{len(broken)} x broken link, the first on line {line}: {target!r} ({reason})"))

return findings
```

`resolve_link`, which reads a target like a browser on the repository page:

```python
# 1. An empty target and an address with a scheme are not looked up
if not target or target.startswith("//") or re.match(r"[A-Za-z][A-Za-z0-9+.\-]*:", target):
    return None

# 2. The anchor and a query go off; a target that holds only an anchor points to the same file
address, _, anchor = target.partition("#")
address = unquote(address.partition("?")[0])
if not address:
    return source, unquote(anchor)

# 3. A leading slash starts at the library folder; any other target starts at the folder of the file
joined = address.lstrip("/") if address.startswith("/") else posixpath.join(posixpath.dirname(source), address)
path = posixpath.normpath(joined)
return ("" if path == "." else path), unquote(anchor)
```

`_slugify_heading`, the anchor that GitHub gives a heading:

```python
# 1. A link keeps its text and loses its address
text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip())

# 2. A code span keeps its text (`<IMPORT>` in it is a word); an HTML tag outside a code span is not shown
parts = re.split(r"(`[^`]*`)", text)
text = "".join(part.strip("`") if index % 2 else re.sub(r"</?[A-Za-z][^>]*>", "", part) for index, part in enumerate(parts))

# 3. Nothing is stripped after the removal, so an emoji in front leaves a hyphen: `🧭 Table of Contents` is `-table-of-contents`
text = re.sub(r"[^\w\- \ufe0f]", "", text.replace("*", "").lower())
return text.replace(" ", "-")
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

### The rules of the author

A deviation that was meant is not an exception written into the code but a **rule with a reason**. The author writes it in
the `pyproject.toml` of the library, so that no new file appears in the skeleton and the next reader sees why.

```toml
[[tool.simplibs-guide.check.ignore]]
path = "docs/**"
reason = "the guides write the tokens and the TODO marker of the skeleton on purpose, to describe them"

[[tool.simplibs-guide.check.ignore]]
path = "docs/readme/examples/**"
checks = ["link-broken"]
reason = "the examples are READMEs of other libraries, so their links point into those libraries"
```

| Key | Meaning |
|---|---|
| `path` | A pattern relative to the library folder, written with `/`. `*` stands for a part of a name, `?` for one character and `**` for any folders: `docs/**` is every file below `docs/`, `**/*.md` every Markdown file. |
| `reason` | Why the files may keep what the checks would report. Required: a text that is not empty. |
| `checks` | Optional. The checks that leave the files out: any of `token-left`, `todo-left`, `comment-left`, `placeholder-left`, `link-broken`, `typing-differs`, `coverage-differs`, `keyword-missing`, `legend-missing` and `dependency-differs`. Without it, the first four. |

**What a rule leaves out.** A rule without `checks` leaves its files out of the four searches for something left
(`token-left`, `todo-left`, `comment-left`, `placeholder-left`); the links of those files are still checked. A rule
that names `link-broken` leaves its files out of the check of the links and of nothing else; to leave them out of a search
too, the rule names it as well (`checks = ["todo-left", "link-broken"]`). Besides the checks of a text, only the five from `typing-differs` to `dependency-differs` can be named, because an author may have a reason to differ there; the rule names the file the finding is about. A file that
is missing or that differs from its template is still reported: that is a deviation of the skeleton and not of a text,
and the checks of versions and years read the files they need as before.

**The target of a link may lie in a file that a rule leaves out.** The headings of such a file are still read, so a link to
it is checked.

**A rule that matches no file is a finding.** `ignore-unused` has the path `pyproject.toml#<pattern>`, so that two
unused rules have two ids, and it asks to delete the rule: a rule that outlived its files would only hide the next
file of that name. A rule is used when it matches any file of the folder, whatever check it names.

**A wrong rule stops the check.** A rule that is read wrong could leave out a file that should be searched, so a
mistake ends in `GUIDE_CHECK_IGNORE_INVALID_ERROR` ([below](#errors-of-this-package)) and not in a guess. The mistakes
are: `ignore` is not an array of tables; a table has a key other than `path`, `reason` and `checks` (a typo such as `reasn`
does not pass as a rule without a reason); a `path` or a `reason` is not a text or is empty; a `path` is absolute, has a
backslash or has a `..`; `checks` is not a list of at least one name from the table above.

**Example usage:**
```python
pyproject = Path("simplibs-text/pyproject.toml")
pyproject.write_text(pyproject.read_text() + '\n[[tool.simplibs-guide.check.ignore]]\npath = "CHANGELOG.md"\nreason = "not written yet"\n')
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["id"] == "todo-left:CHANGELOG.md"]
# -> []
pyproject.write_text(pyproject.read_text() + '\n[[tool.simplibs-guide.check.ignore]]\npath = "docs/**"\nreason = "no docs yet"\n')
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["check"] == "ignore-unused"]
# -> ['ignore-unused:pyproject.toml#docs/**']
```

A rule that names `link-broken` leaves a page out of the check of the links and not out of the searches:

```python
Path("simplibs-text/docs/guide.md").write_text("[a](nope.md) TODO(simplibs)\n")
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["path"] == "docs/guide.md"]
# -> ['todo-left:docs/guide.md', 'link-broken:docs/guide.md']
rule = '\n[[tool.simplibs-guide.check.ignore]]\npath = "docs/**"\nchecks = ["link-broken"]\nreason = "meant"\n'
pyproject.write_text(pyproject.read_text() + rule)
[finding["id"] for finding in check_library(Path("simplibs-text")) if finding["path"] == "docs/guide.md"]
# -> ['todo-left:docs/guide.md']
```

<details>
<summary>🔍 Under the hood</summary>

`apply_ignore_rules`:

```python
# 1. Only the rules that name this check count; a rule without `checks` names the four searches for something left
patterns = [rule["path"] for rule in rules if check in rule.get("checks", DEFAULT_IGNORED_CHECKS)]

# 2. A file stays when no pattern matches it
return {path: text for path, text in texts.items() if not any(matches_glob(path, pattern) for pattern in patterns)}
```

`find_unused_ignore_rules`:

```python
# 1. A rule that matches nothing is a leftover; it would only hide the next file of that name
return [
    make_finding("ignore-unused", f"pyproject.toml#{rule['path']}", f"the rule {rule['path']!r} of `[tool.simplibs-guide.check]` matches no file; delete it")
    for rule in rules
    if not any(matches_glob(path, rule["path"]) for path in texts)
]
```

`matches_glob`, which is why neither `fnmatch` (its `*` crosses a `/`) nor `Path.match` (no `**` before Python 3.13) is used:

```python
# 1. A pattern is built segment by segment, so that `*` never crosses a `/`
segments = pattern.split("/")
last = len(segments) - 1
expression = ""
for index, segment in enumerate(segments):
    if segment == "**":
        expression += ".+" if index == last else "(?:[^/]+/)*"
        continue
    expression += "".join("[^/]*" if char == "*" else "[^/]" if char == "?" else re.escape(char) for char in segment)
    if index != last:
        expression += "/"

# 2. The whole path must fit
return re.fullmatch(expression, path) is not None
```

</details>

> 💡 This library has such rules for its own guides, templates and tests: they describe the tokens and the `TODO`
> marker, so they have to write them.

---

### What the checks read

The folder is read **once**, in a fixed order, so the findings come in the same order in every run. The walk lists every file,
and the texts are those of them that are UTF-8 text: a link may point to an image or a script, and only a text has links to read.

| What is not read | Where | Why |
|---|---|---|
| `.git`, `.venv`, `venv`, `_old`, `.idea`, `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `htmlcov`, `node_modules` | at any depth | not part of the repository: made by git, the editor, the tests and the tools |
| a folder that ends with `.egg-info` | at any depth | made by setuptools |
| `dist`, `build`, `__DOC__` | **the root only** | a library may have a package of that name (`simplibs-build` has `src/simplibs/build/`), and it is code |
| everything in `__DOC__/`; in the root the six tools by their whole names (`_create_files.py`, `_create_files_test.txt`, `_create_code_zip.py`, `_fix_line_endings.py`, `_create_batch.py`, `_create_bare_batch.py`) and the files that fit `*_batch.txt` | the working files | they serve the writing, not the reader; `.gitignore` leaves them out |
| a file that is not UTF-8 text | anywhere | an image or a compiled file has nothing to search |

> 💡 `_old` is the folder where the author keeps a copy while working, and its name is exact on purpose: a prefix such as
> `_old*` could leave a real folder unread without a word, while a forgotten `_old2` is read, and its findings are loud.

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. Walk the folder without the folders that are not part of the repository
files: list[str] = []
for folder, subfolders, names in os.walk(root):
    at_root = Path(folder) == root
    subfolders[:] = sorted(
        name for name in subfolders
        if name not in IGNORED_FOLDERS
        and not name.endswith(".egg-info")
        and not (at_root and name in IGNORED_ROOT_FOLDERS)
    )

    # 2. A name that is no file (a link to nothing) is not listed; the working files are not part of the repository
    for name in sorted(names):
        path = Path(folder) / name
        relative = path.relative_to(root).as_posix()
        if path.is_file() and not is_working_file(relative):
            files.append(relative)

return files
```

and `read_repository_texts`, which reads the files of that list:

```python
# 1. Every file of the repository, in a fixed order
texts: dict[str, str] = {}
for relative in iter_repository_files(root):

    # 2. A file that is not text (an image, a compiled file) has nothing to search
    try:
        texts[relative] = (root / relative).read_bytes().decode("utf-8")
    except (UnicodeDecodeError, OSError):
        continue

return texts
```

```python
# 1. Everything in `__DOC__/`
if target.startswith("__DOC__/"):
    return True

# 2. A file of the root, by its whole name or by a pattern; a path with a slash lies deeper and never fits (the `*` of a pattern would cross folders)
if "/" in target:
    return False

return target in WORKING_ROOT_FILES or any(fnmatch.fnmatchcase(target, pattern) for pattern in WORKING_ROOT_FILE_PATTERNS)
```

</details>

> 💡 Only the two documents a reader meets first (`README.md` and `CHANGELOG.md`) are searched for comments and
> placeholders. In a source file, a guide or a template they are meant, and searching there would only make noise.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](../README_GUIDE_EXCEPTIONS.md); the name starts with `GUIDE_`. The first is raised before anything is read, so
the message is about the path and not about a missing file inside it; the second after the folder is read, when
`pyproject.toml` holds rules that are not valid.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_CHECK_FOLDER_MISSING_ERROR` | `check_library` | the folder to check does not exist or is not a folder |
| `GUIDE_CHECK_IGNORE_INVALID_ERROR` | `check_library` | the rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not an array of tables with a `path`, a `reason` and, if needed, `checks`; or a `path` leaves the library folder; or `checks` names a check that cannot be left out |

<details>
<summary>🔍 Under the hood</summary>

```python
# 1. A path that is not a folder cannot be checked; the card is built here, in the one file
if not folder.is_dir():
    raise GuideError(
        error_name="GUIDE_CHECK_FOLDER_MISSING_ERROR",
        what="The folder to check does not exist or is not a folder.",
        value=str(folder),
        expected="the folder of a library, `simplibs-<name>`",
        how_to_fix=(
            "Give the path of the folder of the library: `simplibs-guide check <folder>`.",
            "Or run the command inside that folder, without an argument.",
        ),
    )
```

`validate_ignore_rules`, which `read_ignore_rules` calls when the key `ignore` is there (six conditions, one error card, so the card lives once in `_raise_check_ignore_invalid_error`):

```python
# 1. The rules are an array of tables
if not isinstance(value, list):
    raise_check_ignore_invalid_error("`ignore` must be an array of tables", value)

for rule in value:
    # 2. Each rule is a table with a `path`, a `reason` and, if needed, `checks`, and nothing else, so that a typo does not pass
    if not isinstance(rule, dict):
        raise_check_ignore_invalid_error("a rule must be a table with a `path` and a `reason`", rule)
    if set(rule) - {"path", "reason", "checks"}:
        raise_check_ignore_invalid_error("a rule has only a `path`, a `reason` and, if needed, `checks`", rule)
    for key in ("path", "reason"):
        if not isinstance(rule.get(key), str) or not rule[key].strip():
            raise_check_ignore_invalid_error(f"a rule needs a `{key}` that is a text and is not empty", rule)

    # 3. The pattern is relative to the library folder and written with `/`
    path = rule["path"]
    if path.startswith("/") or "\\" in path or ".." in path.split("/"):
        raise_check_ignore_invalid_error("a `path` is relative to the library folder, is written with `/` and has no `..`", rule)

    # 4. The names of the checks are known ones, so that a typo does not leave a file out of nothing
    if "checks" in rule:
        names = rule["checks"]
        if not isinstance(names, list) or not names or any(not isinstance(name, str) or name not in known_checks for name in names):
            raise_check_ignore_invalid_error(f"`checks` is a list of at least one name, each one of: {', '.join(known_checks)}", rule)
```

</details>

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#-logiccheck_library--list-what-is-not-ready)

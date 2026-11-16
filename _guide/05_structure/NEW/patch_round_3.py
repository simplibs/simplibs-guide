from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"
MAIN_README_GUIDE = ROOT / "docs" / "readme_guides" / "main_readmes" / "README_GUIDE_MAIN_README.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""Every library puts its folder inside `src/simplibs/`, and all installed libraries meet in one `simplibs` folder. If two of them brought an `__init__.py` of their own, they would overwrite each other. Without it
`simplibs` is a namespace that each library only adds its own folder to, and the libraries can be installed in any combination.""",
            r"""`simplibs` is a **namespace shared by every library of the system**: each library only adds its own folder (`simplibs/<IMPORT>/`) to it, and any
combination of libraries can be installed together. A namespace of this kind has no `__init__.py`. If one library brought one, it would claim `simplibs`
for itself, and the imports of the other simplibs libraries would stop working.""",
        ),
    ],
    MAIN_README_GUIDE: [
        (
            r"""([README_GUIDE_PROJECT](../README_GUIDE_PROJECT.md#testsyml-and-the-tests-badge)); add the badge in the same""",
            r"""([README_GUIDE_STRUCTURE](../../structure_guides/README_GUIDE_STRUCTURE.md#44-testsyml-and-the-tests-badge)); add the badge in the same""",
        ),
        (
            r"""* **Line endings** (LF or CRLF) for the whole repository belong to
  [README_GUIDE_PROJECT](../README_GUIDE_PROJECT.md#open-questions); the rule above assumes LF.""",
            r"""* **Line endings** are LF for the whole repository, which `.gitattributes` enforces
  ([README_GUIDE_STRUCTURE](../../structure_guides/README_GUIDE_STRUCTURE.md#42-gitattributes)); the rule above assumes LF.""",
        ),
    ],
}

# For every file, optionally: sections to replace as a whole, (heading line, new section text).
# A section runs from its heading to the next line that is exactly `---`.
SECTIONS: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            "## 4. File by file",
            r"""## 4. File by file

Every file has the same card: **its kind** ([chapter 3](#3-five-kinds-of-file)), **its template**, **what to do** and **why**. The order is the order of work: first the files that need no thinking, then those that do.

### 4.1 `.gitignore`

| | |
|---|---|
| Kind | copy |
| Template | [`.gitignore.template`](templates/.gitignore.template) |
| Becomes | `.gitignore` in the root |

**The rule:** one file, the same in every library. *Why:* what has to stay out of the repository comes from the tools (Python, pytest, the build, PyCharm), not from the library. A library with a list of its own either has a reason, which is written down, or has a mistake.

| Lines | What they keep out | Why |
|---|---|---|
| `.venv/`, `venv/` | the virtual environment | every machine makes its own, and it is large |
| `__DOC__/`, `__NEW__/` | the author's drawers | working files and drafts never belong to the library ([chapter 6](#6-outside-the-repository)); `__NEW__/` is a concept that is no longer used |
| `**/__pycache__/`, `*.pyc`, `*.pyo`, `*.pyd` | compiled Python | it depends on the machine and the version, and Python makes it again |
| `dist/`, `build/`, `*.egg-info/` | what a build leaves | it is made from the repository, so it is not part of it |
| `*.zip` | the code zip made by the packing script | it is a copy of the code, and a copy committed beside the code goes out of date |
| `.idea/` | the settings of PyCharm | they belong to one person |
| `.pytest_cache/` | the cache of pytest | the next run makes it again |
| `.coverage`, `.coverage.*`, `htmlcov/` | the results of a coverage run | `.coverage` is the file of the last run, `.coverage.*` what parallel runs leave |
| `.DS_Store`, `Thumbs.db` | what macOS and Windows put into folders | it is not the library's |
| `.env` | local settings | it may hold secrets |

Two things worth knowing:

* **A new ignore line does not remove a file git already tracks.** A `.coverage` that was committed once stays in the repository until `git rm --cached .coverage` removes it from the tracking.
* **A line can be turned off on purpose.** A library that really contains a zip file comments the `*.zip` line out (or adds `!that-file.zip` under it), with the reason in a comment next to it.

[▲ Back to top](#-table-of-contents)

### 4.2 `.gitattributes`

| | |
|---|---|
| Kind | copy |
| Template | [`.gitattributes.template`](templates/.gitattributes.template) |
| Becomes | `.gitattributes` in the root |

**What it is:** a file that tells git **how to treat certain files**. It looks like `.gitignore`: a pattern and then the attributes. The first line of ours is

```
* text=auto eol=lf
```

It means: git decides itself which files are text, keeps them with LF line endings in the repository, and **checks them out with LF on every system, Windows included**. The next lines (`*.zip binary` and two others) name files that are never read as text.

**The rule:** every library has it, identical. *Why:* the author works on Windows, and the CI runs on Windows too. How git converts line endings there is a setting of the machine (`core.autocrlf`), not of the repository, so the same commit can arrive as different bytes on different machines. A test that compares an exact text or exact bytes (the libraries `file`, `text` and `extractor` have line endings as their subject) would then pass on one system and fail on another.
The `.gitattributes` file travels with the repository and wins over the setting of the machine. It also matches the scripts, which write LF only.

Worth knowing:

* **It works from the commit on.** The files already in a repository keep their endings until `git add --renormalize .` is run and the result is committed; the `.gitignore` and `LICENSE` of the older libraries still have CRLF. Do it as a commit of its own (`chore: normalize line endings`), because it touches every changed file and would drown a real change.
* **A file that must keep CRLF** (a Windows `.bat` or `.cmd`) gets its own line, `*.bat text eol=crlf`. No library has one now.

[▲ Back to top](#-table-of-contents)

### 4.3 `LICENSE`

| | |
|---|---|
| Kind | tokens |
| Template | [`LICENSE.template`](templates/LICENSE.template) |
| Becomes | `LICENSE` in the root |

**What it is:** the MIT licence. The text is the same in every library; the only thing that changes is the year in the line `Copyright (c) @@YEAR@@ Dalibor Sova (Sudip2708)`.

**The rule:** the year is **the year of the first release** and is not changed afterwards. *Why:* it says when the work was first published; a new number every January would be a new commit in every library for no new information. This is the author's rule, not legal advice.

* The generator fills in the year it **runs** in. If the first release is in a later year, change the number by hand.
* `license = "MIT"` in `pyproject.toml` and the licence badge of the README say the same as this file ([chapter 7](#7-the-same-fact-in-several-places)).

[▲ Back to top](#-table-of-contents)

### 4.4 `tests.yml` and the tests badge

| | |
|---|---|
| Kind | copy |
| Template | [`tests.yml.template`](templates/tests.yml.template) |
| Becomes | `.github/workflows/tests.yml` |

**What it is:** the GitHub Actions workflow that runs the tests on three systems and four Python versions (12 jobs) at every push to `main`, every pull request and on request. Every part of it and its reason is in the [tests guide](../tests_guides/section_testing_setup.md#ci-testsyml); this guide only says what makes it a copy.

**The rule:** the file is **the same in every library, with no name in it.** *Why:* the command is `pytest --cov` with nothing after it. What is measured (`source`), that branches count and the floor (`fail_under`) are in `pyproject.toml`, which is the one place that knows the name. A file with no name in it needs no filling in and cannot be filled in wrongly.

* **The file name is part of the `tests` badge.** The badge in the README points at `.../actions/workflows/tests.yml/badge.svg`, so a renamed file means a broken badge. The badge is added in the same change as the workflow; otherwise it shows a broken image ([main README guide](../readme_guides/main_readmes/README_GUIDE_MAIN_README.md#2-four-badges-in-this-order-exactly)).
* **The matrix and the Python version are one decision.** When the matrix gains or loses a Python, `requires-python`, the classifiers, the Python badge of the README and the matrix change **in the same commit** ([chapter 7](#7-the-same-fact-in-several-places)).
* **The versions of the actions** (`actions/checkout`, `actions/setup-python`) go out of date. The tests guide says when the current ones were last looked up; look them up again when you copy the template.

🟡 Still to come in this chapter: `pyproject.toml`, `CHANGELOG.md`, `README.md`, `src/simplibs/<IMPORT>/`, `tests/`, `docs/`.""",
        ),
    ],
}


def replace_section(text: str, heading: str, new_body: str) -> str:
    if text.count(heading) != 1:
        raise ValueError(f"Expected exactly one heading: {heading!r}")
    start = text.index(heading)
    end = text.index("\n---\n", start)
    return text[:start] + new_body + text[end:]


def main() -> None:
    # 1. Work out every new text in memory; any miss stops the patch before a single file is written.
    results: dict[Path, str] = {}

    for path in {*FILES, *SECTIONS}:
        text = path.read_text(encoding="utf-8")

        for old, new in FILES.get(path, []):
            if text.count(old) != 1:
                raise ValueError(f"Expected exactly one match in {path.name} for: {old[:70]!r}")
            text = text.replace(old, new)

        for heading, body in SECTIONS.get(path, []):
            text = replace_section(text, heading, body)

        results[path] = text

    # 2. Write.
    for path, text in results.items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"Patched: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

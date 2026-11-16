from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""Status: 🟡 **round 3**: chapters 0 to 7 are written, the rest follow.""",
            r"""Status: 🟡 **round 4**: all nine chapters are written; the tools and the release guide follow.""",
        ),
    ],
}

# For every file, optionally: sections to replace as a whole, (heading line, new section text).
# A section runs from its heading to the next line that is exactly `---`.
SECTIONS: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            "## 8. Checklists",
            r"""## 8. Checklists

Two lists, for two moments: **when the skeleton of a new library is ready** and **before the library is uploaded**. Every item is a thing that can be answered yes or no. The reasons are in the chapters the items point to.

### The skeleton is ready

- [ ] The name follows the [rules of the name](#the-rules-of-the-name): `NAME` in lowercase letters, digits and single hyphens, `IMPORT` is not a Python keyword.
- [ ] The items of the [repository table](#1-the-repository-at-a-glance) exist (all but `docs/`, which appears with the first helper README, [4.10](#410-docs)), and nothing else lies in the root.
- [ ] `.gitignore`, `.gitattributes` and `tests.yml` are **identical to their templates** (kind *copy*).
- [ ] No token `@@…@@` is left anywhere; the year in `LICENSE` is set.
- [ ] `src/simplibs/` has **no** `__init__.py`; `py.typed` is **empty** and lies next to the library's `__init__.py` ([4.8](#48-srcsimplibsimport)).
- [ ] `dependencies` in `pyproject.toml` is filled in (or is `[]`), so that `pip install -e ".[dev]"` can run.
- [ ] `pytest` passes the first test, `test_public_api.py` ([4.9](#49-tests)).

### Ready for upload

- [ ] **Nothing is left to do:** a search of the whole repository for `TODO(simplibs)` finds nothing (in PyCharm *Find in Files*, `Ctrl+Shift+F`; in a terminal `grep -rn "TODO(simplibs)" .`), and the headers of the templates are deleted ([chapter 3](#3-five-kinds-of-file)).
- [ ] The README has **no comment** (`<!--`) and **no `<PLACEHOLDER>`** left ([4.7](#47-readmemd)); the CHANGELOG has no comment left.
- [ ] **Every row of the table in [chapter 7](#7-the-same-fact-in-several-places) agrees:** the Python versions, the name, the version, the dependencies, the error names, the licence, the public names, the helper READMEs, the typing marker, the tests badge.
- [ ] `CHANGELOG.md` has the section of the version with **a real date** and the five fixed sections ([4.6](#46-changelogmd)).
- [ ] The tests pass on the author's machine with the floor met (`python -m pytest --cov --cov-report=term-missing`), and the CI is green in **all** its jobs ([4.4](#44-testsyml-and-the-tests-badge)).
- [ ] `dist/`, `build/` and `*.egg-info/` were deleted **before** the build, and the wheel contains `py.typed` (`python -m build`, then `python -m zipfile -l dist/*.whl`).
- [ ] The root holds only the ten items; the working files lie in `__DOC__/` ([chapter 6](#6-outside-the-repository)).
- [ ] No secret (token, recovery code, password) lies anywhere in the folder.

🟡 The steps of the upload itself belong to the release guide, which is still to be written.

### What will check it

| Check | What it verifies | Until it exists |
|---|---|---|
| the skeleton against `MANIFEST.toml` | the files exist, the copies are identical, no token is left | compare by eye and search for `@@` |
| the search for `TODO(simplibs)` | that nothing is unfinished | the search above |
| `check_project` 🟡 | the rows of the table in [chapter 7](#7-the-same-fact-in-several-places): `pyproject.toml` × README × CHANGELOG × code | go through the table row by row |
| the README search 🟡 | no `<!--` and no `<PLACEHOLDER>` is left | read the README once |

Tools marked 🟡 are planned; they are written after this guide, so that they check what the guide says and not the other way round.

[▲ Back to top](#-table-of-contents)""",
        ),
        (
            "## 9. Open questions",
            r"""## 9. Open questions

Seen, **not yet decided**:

* **Where the tools live.** The unpacking script, the packing script (`zip`, which is also meant to leave out everything that `.gitignore` names) and the generator are the author's working tools. Whether they become commands of `simplibs-guide`, and under which names, is decided in the chapter on tools. With it comes the question whether the names of the working files are also on the lines of `.gitignore`, as a safety net ([chapter 6](#6-outside-the-repository)).
* **The generator.** What it asks (the name, a one-sentence description, the dependencies), how it behaves where a file already exists (`--force`, `--dry-run`), whether it runs `git init` (the proposal: only on request) and that it never creates `.venv`.
* **The year in `LICENSE`.** The generator fills in the year it **runs** in, and the rule says the year of the first release; the two differ when a library is started in one year and released in the next ([4.3](#43-license)).
* **The public names** (the row marked 🟡 in [chapter 7](#7-the-same-fact-in-several-places)). Whether the README and the helper READMEs must list exactly what `__all__` holds is not written as a rule anywhere.
* **Checking the README.** A finished README has no `TODO(simplibs)`, because its placeholders are `<…>`; how a tool recognizes an unfinished one ([4.7](#47-readmemd)) is open.
* **The upload.** The steps of the release, the choice between the manual `twine` upload and an upload from GitHub Actions without a token (*Trusted Publishing*), and the optional step `twine check dist/*`, which the author knowingly skips, are in the release guide.
* **`Development Status`.** The template jumps from `3 - Alpha` to `5 - Production/Stable` at 1.0.0 and leaves `4 - Beta` out ([4.5](#45-pyprojecttoml)); whether that is the rule for every library is not confirmed.
* **A `__version__` in the root.** The version lives in `pyproject.toml` only, and the template of the root holds no `__version__`; whether a library should offer it is not covered.
* **Libraries to bring in line,** seen when this guide was written: `text` has no classifier `Typing :: Typed`; the classifiers of `cli`, `extractor` and `text` stop at Python 3.13 while the matrix of the template has 3.14; their `pyproject.toml` has no `fail_under`; the `.gitignore` and `LICENSE` of the older libraries have CRLF endings and there is no `.gitattributes`; the `CHANGELOG` of `file` has the older sections and wrapped lines, that of `cli` has a template comment left in it, and that of `logger` has one line twice and an empty bullet. Each is corrected when its library is next touched.

[▲ Back to top](#-table-of-contents)""",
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

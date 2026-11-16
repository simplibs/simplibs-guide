from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""Status: 🟡 **round 2**: chapters 0 to 6 are written, the rest follow.""",
            r"""Status: 🟡 **round 3**: chapters 0 to 7 are written, the rest follow.""",
        ),
        (
            r"""When the matrix gains or loses a Python, `requires-python`, the classifiers, the Python badge of the README and the matrix change **in the same commit**""",
            r"""When the matrix gains or loses a Python, `requires-python`, the classifiers, the Python badge of the README and its *Installation* sentence change **in the same commit**""",
        ),
    ],
}

# For every file, optionally: sections to replace as a whole, (heading line, new section text).
# A section runs from its heading to the next line that is exactly `---`.
SECTIONS: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            "## 7. The same fact in several places",
            r"""## 7. The same fact in several places

A fact about a library is often written **in more than one file**: the Python version stands in five places, the dependencies in four, the error names in five. Nothing keeps those places equal except the author, and a place that is forgotten gives no sign. This chapter lists the facts and says **where each one is decided and where else it stands**.

*Why it matters:* the places drift apart silently. A reader who finds `3.13` in one file and `3.14` in another does not know which is true, and neither does a check. It has already happened in a small way: the matrix of the `tests.yml` template gained Python 3.14 while the classifiers of the libraries stop at 3.13.

**The rule:** a fact is **decided in one place**, and every other place is derived from it (by the generator) or compared with it (by a check). When the fact changes, the source is changed first and **every other place in the same commit**.

### The facts

| Fact | Decided in | Also stands in | What must agree |
|---|---|---|---|
| **The Python versions** | `requires-python` (the lowest) and the matrix of `tests.yml` (the others) | the `Programming Language :: Python :: 3.x` classifiers; the Python badge (`3.11%2B`); the sentence *Requires Python …* in *Installation* | the lowest version is the same in `requires-python`, the badge and *Installation*; the classifiers list **every** version of the matrix |
| **The name** | the name of the repository (`NAME`) | `name`, the four URLs, `source`, `package-data` and the entry point in `pyproject.toml`; the folder `src/simplibs/<IMPORT>/`; the badges, links and snippets of the README; `PACKAGE_NAME` in the tests; the names of the helper READMEs and the prefix of the error names | each shape comes from the one name ([chapter 2](#2-names-one-name-three-shapes)) |
| **The version** | `version` in `pyproject.toml` | the top heading `## [x.y.z]` of `CHANGELOG.md`; the git tag `vx.y.z`; the title of the GitHub Release | the same number (the PyPI badge reads it from PyPI and holds no number) |
| **The dependencies** | `dependencies` in `pyproject.toml` | the README, *Installation* and *Related libraries*; the *Dependencies* section of the release in `CHANGELOG.md` | the same packages, **in the same order**, with the same sentence of what each is used for; *Related libraries* may list more, but never fewer |
| **The error names** | the code (the raisers) | the *Exceptions* table of the README; the helper READMEs; the `Error names:` line of the CHANGELOG; the tests, which assert `error_name` | the same set: **every name in the code, no more and no less**, and all with the same prefix |
| **The licence** | the file `LICENSE` | `license = "MIT"`; the Licence badge; the About block | MIT everywhere; the year only in `LICENSE` |
| **The public names** 🟡 | `__all__` of the root | `test_public_api.py`; the quick reference of the README; the helper READMEs; the CHANGELOG | what is public is also tested and documented |
| **The helper READMEs** | the files in `docs/` | the links in the main README; the *Documentation* bullet of the CHANGELOG | every file is linked, and every link leads to a file |
| **The typing marker** | the file `py.typed` | `package-data`; the classifier `Typing :: Typed`; the built wheel | all four ([4.8](#48-srcsimplibsimport)) |
| **The tests badge** | the file `.github/workflows/tests.yml` | the address of the badge in the README | the file name in the address ([4.4](#44-testsyml-and-the-tests-badge)) |

### Two things to know

* **The CHANGELOG is history.** What it says about the Python versions, the dependencies and the error names is true **for the release it describes**, and is not changed when the library changes later. It is compared with the code only at its own release, and the newest release is the one that must agree with the files as they are now.
* **Derived and checked are two different safeguards.** The generator **derives** what follows from the name or the date (the name in its shapes, the year), so it cannot be typed wrongly. What the author decides (the versions, the dependencies, the error names) can only be **checked**, because two places written by two thoughts can differ. A tool for that (`check_project`) is planned ([chapter 8](#8-checklists)); until it exists, this table is the checklist.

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

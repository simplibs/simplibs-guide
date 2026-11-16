from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""🟡 Still to come in this chapter: `CHANGELOG.md`, `README.md`, `src/simplibs/<IMPORT>/`, `tests/`, `docs/`.""",
            r"""### 4.6 `CHANGELOG.md`

| | |
|---|---|
| Kind | fill |
| Template | [`CHANGELOG.md.template`](templates/CHANGELOG.md.template) |
| Becomes | `CHANGELOG.md` in the root |

**What it is:** the history of the library, one section per release. It follows [Keep a Changelog](https://keepachangelog.com/) and [Semantic Versioning](https://semver.org/). The section of a release is also **the text of its GitHub Release**, which is copied from here, so it is written for a reader who knows nothing else.

**The rule:** the frame and the legend are fixed, the content is written by the author, and **the sub-headings of a release come from one vocabulary.**

| Part | Kind | What it is |
|---|---|---|
| the opening paragraph and the legend at the end | fixed | the same in every library, copied |
| `## [x.y.z] - YYYY-MM-DD` | filled in | the version (the same as `version` in `pyproject.toml`) and the date of the release |
| `#### <domain>` sections | **the author** | one per area of the library, named after the folder that holds it |
| `#### Exceptions`, `Typing`, `Documentation`, `Tests & CI`, `Dependencies` | fixed names, in this order | the same five at the end of every first release |

*Why a fixed vocabulary:* a reader who knows where *Dependencies* is in one changelog knows it in all of them, and a script can check that the five are there. The names of the domains stay free, because the library decides what its areas are.

### The rules of the lines

1. **One bullet is one line.** The line is not broken at 80 characters. *Why:* one idea per line makes a change visible in a diff and a name findable by a search.
2. **A public name is in backticks with its signature,** then a dash and what it does: `` `is_interactive()` — whether both standard input and standard output are terminals ``. *Why:* the reader sees the call and the meaning at once.
3. **The newest release is at the top.** A later release is a new `## [x.y.z] - date` section **above** the old one, with the types of the [legend](#the-legend) as `###` headings (🔄 Changed, ✨ Added, 🐛 Fixed, 📋 Improved, ⚠️ Deprecated, 🗑️ Removed). Only what changed is written, and the five sections of the first release are not repeated.
4. **A guidance comment is always `<!-- TODO(simplibs): … -->`.** *Why:* a comment of the template that stays behind in a released changelog has happened; with a `TODO` inside, the search finds it ([chapter 3](#3-five-kinds-of-file)).

### The five fixed sections

| Section | What it says | Where the same list stands |
|---|---|---|
| **Exceptions** | whether the library has exceptions of its own, otherwise which ones of `simplibs-exception` it raises; then `Error names:` with **every name from the code, no more and no less** | the README, *Exceptions* |
| **Typing** | the `py.typed` marker and that it is in the wheel (the sentence is the same in every library) | `pyproject.toml`, `package-data` |
| **Documentation** | the main README and the names of the helper READMEs | `docs/` |
| **Tests & CI** | 100 % coverage, the workflow with its systems and Pythons, the `dev` extra | `tests.yml`, `pyproject.toml` |
| **Dependencies** | one bullet per runtime dependency, in the order of `pyproject.toml`, with what it is used for | `pyproject.toml`, the README, *Installation* |

The lists that stand in several places are the reason for [chapter 7](#7-the-same-fact-in-several-places).

### The legend

The legend at the end explains the six emoji of the headings and is **a copy**: it is the same in every library. *When not:* the older changelogs wrap its lines and some use other section names (*Package Layout*, *Quality Assurance*); they are brought in line when each is next touched.

[▲ Back to top](#-table-of-contents)

### 4.7 `README.md`

| | |
|---|---|
| Kind | fill |
| Template | [`README_MAIN.md.template`](../readme_guides/main_readmes/README_MAIN.md.template) |
| Becomes | `README.md` in the root |

**What it is:** the front page of the repository and the page of the package on PyPI. **What it contains and how it is written is the job of the [main README guide](../readme_guides/main_readmes/README_GUIDE_MAIN_README.md).** This guide only says what happens to the file when a library starts.

| What | Who |
|---|---|
| the name in the badges, links and snippets (`@@NAME@@`, `@@IMPORT@@`), the prefix of the names (`@@UPPER@@`) | the generator |
| the closing block *About simplibs* (`@@ABOUT@@`) | the generator: the whole of `ABOUT_SIMPLIBS.md`, unchanged ([rule 3](../readme_guides/main_readmes/README_GUIDE_MAIN_README.md#3-the-about-block-is-pasted-never-rewritten) of the main README guide) |
| every `<PLACEHOLDER>`, the OPTIONAL blocks, the comments | **the author** |

*Why the About block is a copy:* it is the same sentence in every library, so it has **one source**, and a change is made once.

**What a finished README must agree with** (details in [chapter 7](#7-the-same-fact-in-several-places)): the four badges ([4.4](#44-testsyml-and-the-tests-badge)), the Python version, the list of dependencies in *Installation*, the table of the error names, and the helper READMEs it links.

**Finding what is left:** the generated file has **one** `TODO(simplibs)`, in the header, because the placeholders of a README are written as `<…>` ([chapter 0](#0-how-to-read-this-guide)). Delete the header, then search the README for `<!--` (no comment may stay) and read it once for any `<` that is not code. A check that does it for you is planned ([chapter 8](#8-checklists)).

[▲ Back to top](#-table-of-contents)

🟡 Still to come in this chapter: `src/simplibs/<IMPORT>/`, `tests/`, `docs/`.""",
        ),
    ],
}


def main() -> None:
    # 1. Work out every new text in memory; any miss stops the patch before a single file is written.
    results: dict[Path, str] = {}

    for path, replacements in FILES.items():
        text = path.read_text(encoding="utf-8")

        for old, new in replacements:
            if text.count(old) != 1:
                raise ValueError(f"Expected exactly one match in {path.name} for: {old[:70]!r}")
            text = text.replace(old, new)

        results[path] = text

    # 2. Write.
    for path, text in results.items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"Patched: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

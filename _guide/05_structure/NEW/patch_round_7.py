from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""Status: 🟡 **round 1**: chapters 0 to 3 are written, the rest follow.""",
            r"""Status: 🟡 **round 2**: chapters 0 to 6 are written, the rest follow.""",
        ),
    ],
}

# For every file, optionally: sections to replace as a whole, (heading line, new section text).
# A section runs from its heading to the next line that is exactly `---`.
SECTIONS: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            "## 5. What appears by itself",
            r"""## 5. What appears by itself

Some things lie in the folder of a library, or in the repository tree, that **nobody writes and nobody commits**. A tool makes them. They are in the repository table of [chapter 1](#1-the-repository-at-a-glance) as ❌, and this chapter says **who makes each, when, and whether it can be deleted**, so that a reader who sees `dist/` in the folder knows that it belongs there.

*Why this chapter exists:* a folder with unknown things in it is a folder you are afraid to clean. When every such thing has a name, a maker and a verdict, nothing is mysterious and nothing is committed by mistake.

| Item | Who makes it, and when | Can it be deleted? | Why git leaves it out |
|---|---|---|---|
| `.git/` | `git init`; it holds the whole history | **never**: it *is* the repository | git does not track its own folder, so no ignore line is needed |
| `.venv/` | PyCharm when the project interpreter is set, or `python -m venv .venv` | yes; `pip install -e ".[dev]"` makes the working environment again | large, and every machine makes its own |
| `.idea/` | PyCharm | yes; the editor writes it again | the settings of one person |
| `__pycache__/`, `*.pyc` | Python, on every import | yes | compiled for one machine and one version |
| `.pytest_cache/` | pytest, on every run | yes | the next run makes it again |
| `.coverage` | `pytest --cov`, at the end of a run | yes | the data of the last run |
| `.coverage.*` | parallel coverage runs | yes | the same |
| `htmlcov/` | only when someone asks for an HTML report (`--cov-report=html`); the CI of the template does not | yes | a report, not a source |
| `dist/` | `python -m build`: the wheel and the sdist that are uploaded | yes, and it is cleaned **before** each build so that an old file is not uploaded again | made from the repository, so it is not part of it |
| `build/` | the same build | yes | the same |
| `*.egg-info/` (`src/simplibs_<IMPORT>.egg-info`) | setuptools, at a build or at `pip install -e .` | yes; if something stops importing afterwards, run `pip install -e ".[dev]"` again | metadata that the install makes |

**The rule:** nothing in this table is written by hand, and nothing is committed. All of it except `.git/` is on the lines of the [`.gitignore`](#41-gitignore).

**If you see one of them in `git status`,** the `.gitignore` is missing or incomplete, or the file was committed once and is still tracked. An ignore line does not remove a tracked file; `git rm --cached <file>` does.

[▲ Back to top](#-table-of-contents)""",
        ),
        (
            "## 6. Outside the repository",
            r"""## 6. Outside the repository

The author keeps things **beside the code** that do not belong to the library: notes, the starting material, old versions of a file, the scripts that help to write it. They are not part of the repository, and **at upload none of them lies in the root** ([chapter 1](#1-the-repository-at-a-glance)).

### The drawer: `__DOC__/`

`__DOC__/` is the author's drawer for everything that is kept near the code and is not part of it. It is on the first lines of every `.gitignore`, so git never sees it.

* **What goes in:** the material a library was written from, old versions of code, the working files of the next section, anything that is not to be deleted.
* **What the guide does not say:** what is in it, and how it is sorted. It is private, and nothing in the guide or in a tool depends on it.
* **`__NEW__/`** is a second drawer, for new things; the author no longer uses it. It stays in `.gitignore` as a concept: a folder that is never committed, for whatever comes next.

*Why a drawer and not a delete:* a thing that is not needed now may be needed later, and a place that git ignores costs nothing. A root that is empty of it is what [chapter 1](#1-the-repository-at-a-glance) asks for.

### The working files

| File | What it is | While it is used | At upload |
|---|---|---|---|
| a batch (`markdown_batch_NN.txt`) | many files in one text, split by lines `# >>> path` | next to the script that unpacks it | `__DOC__/` |
| `script.py` / the unpacking script | creates the files of a batch | in the root | `__DOC__/` |
| a patch (`patch_round_N.py`) | one correction of existing files | in the root; it runs once | `__DOC__/` |
| `_create_code_zip.py` | packs a folder into a zip, to be handed over | in the folder it packs | `__DOC__/` |

*Why they are working files and not part of the library:* they serve **the writing**, not the reader; a user of the library has no use for them, and a copy kept in every repository would drift apart.

🟡 **Open, for the chapter on tools:** where the tools live in the end (the idea is commands of `simplibs-guide`), and whether the names of the working files are also on the lines of `.gitignore` as a safety net, in case one stays behind.

### What never goes into the folder at all

**Secrets:** access tokens, recovery codes, passwords. They do not belong in a project folder, not even in `__DOC__/`. *Why:* the folder is packed and handed over (a zip, a backup, a conversation with an assistant), and an ignored folder is still inside it. They belong in a password manager.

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

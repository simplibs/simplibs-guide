from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""🟡 Still to come in this chapter: `src/simplibs/<IMPORT>/`, `tests/`, `docs/`.""",
            r"""### 4.8 `src/simplibs/<IMPORT>/`

| | |
|---|---|
| Kind | the folder: made by the generator; `__init__.py`: fill; `py.typed`: empty |
| Template | [`__init__.py.template`](templates/__init__.py.template); `py.typed` has none, it is empty |
| Becomes | `src/simplibs/<IMPORT>/__init__.py` and `src/simplibs/<IMPORT>/py.typed` |

**What lies directly in the folder:**

| Item | Kind | What it is |
|---|---|---|
| `__init__.py` | fill | the root of the library: what leaves it |
| `py.typed` | empty | the marker "this package is typed" |
| `__main__.py` | optional | only where `python -m simplibs.<IMPORT>` runs something |
| the folders and files of the code | **the author** | everything in the [code guide](../code_guides/README_GUIDE_CODE.md) |

**The rule:** the folder is named `IMPORT` and lies in `src/simplibs/` ([chapter 2](#2-names-one-name-three-shapes)), and **the code lives under `src/`.** *Why:* nothing in the root of the repository can then be imported by accident; the tests reach the code the way a user does, through the package.

### `__init__.py`

The template is the root variant of the [code guide](../code_guides/README_GUIDE_CODE.md): the imports of what leaves the library, `__all__` with the same names, and `_DESIGN_NOTES` as **the last statement** of the file (the architecture test checks it). The generated file has an empty `__all__` and a `TODO(simplibs)` in every place the author writes, so it is valid Python from the first minute and the tests can run on a library that has no code yet.

### `py.typed`

An **empty file next to the library's `__init__.py`**, inside `src/simplibs/<IMPORT>/`. One level up, in `src/simplibs/`, it describes no package of the library; that mistake has happened.

*Why it is in every library:* every library has full annotations, and the marker is a promise to the type checkers of the people who use it. A library whose annotations are not complete does not give the promise until they are.

The marker works only when **three things** agree:

| Where | What | Checked by |
|---|---|---|
| the file | `src/simplibs/<IMPORT>/py.typed` | `test_public_api.py` ([tests guide](../tests_guides/section_testing_setup.md#pytyped)) |
| `pyproject.toml` | `package-data` lists it ([4.5](#45-pyprojecttoml)) | the built wheel: `python -m build`, then `python -m zipfile -l dist/*.whl` and look for `py.typed` |
| `pyproject.toml` | the classifier `Typing :: Typed` | the search of PyPI; it is the public side of the promise |

[▲ Back to top](#-table-of-contents)

### 4.9 `tests/`

| | |
|---|---|
| Kind | the file `test_public_api.py`: tokens (from the tests guide); the rest: the author |
| Template | [`test_public_api.template.py`](../tests_guides/templates/test_public_api.template.py), still to be renamed ([MANIFEST](templates/MANIFEST.toml), `status = "pending"`) |
| Becomes | `tests/test_public_api.py` |

**What the tests are and how they are written** is the whole [tests guide](../tests_guides/README_GUIDE_TESTS.md); the folder mirrors `src/simplibs/<IMPORT>/`. This guide says only what the start of a library contains.

**The rule:** a new library starts with **one test, `test_public_api.py`**, and the others are added when there is something to test.

| File | When it appears | Why not earlier |
|---|---|---|
| `test_public_api.py` | with the skeleton | it passes while `__all__` is empty, so the first test run is green, and it fails the moment a name enters `__all__` without being listed |
| `test_architecture.py` | when the library has more than one source file | its first check wants more than the `__init__.py` to look at |
| `conftest.py` | only if some test needs what several files share | an empty `conftest.py` is never created ([tests guide](../tests_guides/section_testing_setup.md#conftestpy)) |

`tests/` has no `__init__.py` (the reason is in the tests guide). With `fail_under = 100` the skeleton keeps 100 %: its only code is the `__init__.py`, which runs when it is imported.

[▲ Back to top](#-table-of-contents)

### 4.10 `docs/`

| | |
|---|---|
| Kind | the author |
| Template | the [helper README guide](../readme_guides/helper_readmes/README_GUIDE_HELPER_READMES.md) has them |
| Becomes | `docs/README_<UPPER>_<DOMAIN>.md` |

**What it is:** the helper READMEs: one detailed reference per area of the library, which the main README links.

**The rule:** `docs/` is **not part of the skeleton.** It appears with the first helper README, and git does not keep an empty folder anyway. *Why:* the helper READMEs describe code, so they are written from the code; an empty frame would only be something to delete.

* The names use `UPPER`: `README_EXTRACTOR_PYTHON_<DOMAIN>.md` ([chapter 2](#2-names-one-name-three-shapes)).
* The folders of `docs/` follow the domains of the code: the files of a sub-package lie in a sub-folder of the same name (`docs/logic/` for `logic/`).
* Every link from the main README to a helper README is a full internet address ([main README guide](../readme_guides/main_readmes/README_GUIDE_MAIN_README.md#1-every-link-is-a-full-internet-address)).

[▲ Back to top](#-table-of-contents)""",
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

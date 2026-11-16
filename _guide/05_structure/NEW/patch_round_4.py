from pathlib import Path


ROOT = Path(__file__).resolve().parent
STRUCTURE = ROOT / "docs" / "structure_guides" / "README_GUIDE_STRUCTURE.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    STRUCTURE: [
        (
            r"""🟡 Still to come in this chapter: `pyproject.toml`, `CHANGELOG.md`, `README.md`, `src/simplibs/<IMPORT>/`, `tests/`, `docs/`.""",
            r"""### 4.5 `pyproject.toml`

| | |
|---|---|
| Kind | fill |
| Template | [`pyproject.toml.template`](templates/pyproject.toml.template) |
| Becomes | `pyproject.toml` in the root |

**What it is:** the one file that says **who the package is** (name, version, description, dependencies), **how it is built** and **how it is tested**. pip, setuptools, pytest and coverage all read it, so a wrong value here is wrong everywhere. It is also the only place that knows the name for the tools: `tests.yml` leaves the name to it.

**The rule:** one frame, the same in every library. Only **five places** are written by the author; everything else is fixed or follows from the name.

| Section | What it holds | Who |
|---|---|---|
| `[build-system]` | the tool that builds the package | fixed |
| `[project]`: `name`, `version`, `readme`, `license`, `requires-python` | the identity | derived or fixed |
| `[project]`: `description`, `keywords`, the `Topic` classifiers, `dependencies` | what the library is | **the author** |
| `[[project.authors]]` | the author | fixed |
| `[project.urls]` | the four links | derived from `NAME` |
| `[project.scripts]` | the command of the library | **the author**, only if there is one |
| `[project.optional-dependencies]` | the `dev` extra | fixed |
| `[tool.pytest…]`, `[tool.coverage…]` | the test settings ([tests guide](../tests_guides/section_testing_setup.md#pyprojecttoml)) | fixed; `source` derived from `IMPORT` |
| `[tool.setuptools…]` | where the code is, and that `py.typed` goes into the wheel | fixed; `package-data` derived from `IMPORT` |

### The fixed and the derived values: why they are what they are

| Key | Value | Why |
|---|---|---|
| `requires` | `setuptools>=77.0.3` | version 77 is the first that understands `license = "MIT"` as a licence name (SPDX) and not as a file |
| `name` | `simplibs-@@NAME@@` | the name of the package on PyPI ([chapter 2](#2-names-one-name-three-shapes)) |
| `version` | `0.1.0` for the first release | the same number as the heading of the release in `CHANGELOG.md` |
| `readme` | `README.md` | PyPI shows it as the page of the package; that is why every link in it is a full internet address ([main README guide](../readme_guides/main_readmes/README_GUIDE_MAIN_README.md#1-every-link-is-a-full-internet-address)) |
| `license` | `MIT` | the same as the file `LICENSE` and the licence badge |
| `requires-python` | `>=3.11` | the oldest Python the tests run on; it agrees with the matrix of `tests.yml`, the classifiers and the Python badge |
| `Development Status` | `3 - Alpha` | every `0.x` is Alpha; from 1.0.0 on `5 - Production/Stable` |
| `Typing :: Typed` | always present | it tells type checkers that the package ships its types; [`py.typed`](#48-srcsimplibsimport) is the other half |
| `package-data` | `py.typed` | **without this section the marker file is not in the wheel**, and type checkers ignore the package |

### The five places the author fills in

1. **`description`:** one sentence that says **what the reader gets**, and ends with a full stop. *Why:* PyPI shows it under the name, in the search results, so it is the first thing a stranger reads.
2. **`keywords`:** five to ten words a person would search for, the topic first, then the three that every library has: `simplibs`, `simplibs-<NAME>` and `developer-tools`. *Why:* the first words bring a person who looks for the topic, the last three let anyone find the whole family.
3. **`classifiers` (the `Topic` lines):** one or two that fit. Everything else in the list is fixed. *Why:* PyPI refuses an upload with a classifier it does not know, so a made-up one is stopped at the door. `Environment :: Console` is added by a library that has a command.
4. **`dependencies`:** one line per package the library **imports at run time**, with a comment saying what it is used for. Details below.
5. **`[project.scripts]`:** only a library with a command. The entry point is `simplibs-<NAME> = "simplibs.<IMPORT>.cli:run_cli"`, and the function returns the exit code.

### `dependencies`

```toml
dependencies = [
    "simplibs-exception>=1.1.4",                  # structured cards (ParamError, StateError, AccessError)
    "simplibs-validate>=0.3.2",                   # @validate_call on the public functions
]
```

* **The lower bound is the version that was current when the dependency was added.** It rises only when the code starts to need something that a newer version brought. *Why:* that version is the one the code was tested with, and the number says nothing false.
* **Only a lower bound, no upper one** (`>=`, never `<`). *Why:* an upper bound would stop an installation the day a dependency is released again, and the libraries of one family are meant to be installed together in their latest versions.
* **Only what the library imports at run time.** The tools of the tests are in the `dev` extra, not here.
* **The same list stands in three places**, in the same order and with the same sentence: here, in the README (*Installation*) and in the CHANGELOG (*Dependencies*) ([chapter 7](#7-the-same-fact-in-several-places)).
* **A library with no dependency** has `dependencies = []`, and the sentence in *Installation* says so.

### From a frame to a file

```toml
dependencies = [
    "TODO(simplibs): one line per runtime dependency, like simplibs-exception>=<version>, with a comment saying what it is used for",
]
```

is, after the author has done the thinking, the block above. If the `TODO` stays, the line is not a package, and that is what is meant to happen ([chapter 3](#3-five-kinds-of-file), rule 5).

[▲ Back to top](#-table-of-contents)

🟡 Still to come in this chapter: `CHANGELOG.md`, `README.md`, `src/simplibs/<IMPORT>/`, `tests/`, `docs/`.""",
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

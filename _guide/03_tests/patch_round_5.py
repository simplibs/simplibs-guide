from pathlib import Path


ROOT = Path(__file__).resolve().parent
HUB = ROOT / "readmes" / "README_GUIDE_TESTS.md"
RECIPES = ROOT / "readmes" / "section_testing_recipes.md"

FILES: dict[Path, list[tuple[str, str]]] = {
    HUB: [
        (
            "Status: 🟡 **round 4 of 5**: this hub (purpose, layout, principles, conventions, tool choice, coverage, checklist) is written.\n"
            "The documents it links to are marked ⏳ in [The guide at a glance](#the-guide-at-a-glance) and arrive in the next rounds.",
            "Status: ✅ **complete**. Piloting on a library without tests is next; what it shows is added here.",
        ),
        ("`tests.yml`, badges | ⏳ round 5 |", "`tests.yml`, badges | ✅ |"),
        ("marker batches, `create_files`, patch scripts | ⏳ round 5 |", "marker batches, `create_files`, patch scripts | ✅ |"),
        (
            "what the author hands over for a new library, and what comes back | ⏳ round 5 |",
            "what the author hands over for a new library, and what comes back | ✅ |\n"
            "| [templates/](../templates/) | `tests.yml`, the `pyproject` test block, `conftest` (a menu of blocks), `test_public_api`, `test_architecture`, `create_files`, `patch` | ✅ |",
        ),
        (
            "├── test_public_api.py                 ◄── the root's `__all__`",
            "├── test_public_api.py                 ◄── the root's `__all__`\n"
            "├── test_architecture.py               ◄── the layout rules (the general part in every library)",
        ),
        (
            "Template: [`templates/conftest.template.py`](../templates/conftest.template.py).",
            "Template: [`templates/conftest.template.py`](../templates/conftest.template.py), a **menu of blocks**: copy only the blocks the library needs.",
        ),
        (
            "do not create an empty one.",
            "do not create an empty one.\n"
            "* **`test_public_api.py` and `test_architecture.py` are in every library.** The architecture test's general part (names, design notes, the mirror) is always on; "
            "its layer check only where the folders are layers. Templates: [`test_public_api.template.py`](../templates/test_public_api.template.py), "
            "[`test_architecture.template.py`](../templates/test_architecture.template.py); the rest of the setup is in [section_testing_setup](section_testing_setup.md).",
        ),
        (
            "- [ ] The public API test lists every name of `__all__`.",
            "- [ ] The public API test lists every name of `__all__`.\n"
            "- [ ] `test_public_api.py` and `test_architecture.py` exist (the layer check filled in only where the folders are layers).",
        ),
        (
            "and `types` annotates `subtests` as `pytest.Item`.",
            "`types` annotates `subtests` as `pytest.Item`, `cli` has neither `test_public_api.py` nor `test_architecture.py`, and the `pyproject.toml` and `tests.yml` of the older "
            "libraries still lack `fail_under = 100` and the newer action versions.",
        ),
    ],
    RECIPES: [
        ("### The architecture test 🟡", "### The architecture test"),
        (
            "It is the mechanical half of this guide, and the one to copy into the next library, with the library's own layer list. So far only `extractor`\n"
            "has it; the first library to adopt it after the guide confirms the template.",
            "It is the mechanical half of this guide, and **every library has it**: the general checks always, the layer check only where the folders are layers\n"
            "([template](../templates/test_architecture.template.py)).",
        ),
        (
            "The file is named `test_public_api.py` in every library.",
            "The file is named `test_public_api.py` in every library and starts from [the template](../templates/test_public_api.template.py).",
        ),
        (
            "* **A test that needs a known state sets it**; it never relies on the default.",
            "* **A test that needs a known state sets it**; it never relies on the default.\n"
            "* **A registry is snapshotted and put back in place.** An autouse fixture copies every module-level registry before the test and, in `finally`, `clear()`s it and "
            "`update()`s it from the copy. It never rebinds the name, because other modules hold the original object ([conftest template](../templates/conftest.template.py), block B).\n"
            "* **A dependency's global switch is isolated by an autouse fixture** (`with styles_disabled(): yield`), so no printed line carries escape codes whatever `NO_COLOR` says "
            "on the machine (block A).\n"
            "* **A real minimal object beats a mock.** `make_action(str.upper)` builds a real `Action` from a function and `dummy_action` is the smallest real one, so the test runs "
            "the library's own code and not a stand-in written to please it (block E).",
        ),
        ("* **The architecture test as a template** (🟡 above): one library, no template file yet.\n", ""),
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

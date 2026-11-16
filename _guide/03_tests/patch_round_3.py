from pathlib import Path


ROOT = Path(__file__).resolve().parent
HUB = ROOT / "readmes" / "README_GUIDE_TESTS.md"
DOC = ROOT / "readmes" / "README_GUIDE_TESTS_EXCEPTION_FUNCTION.md"

HUB_REPLACEMENTS = [
    ("Status: 🟡 **round 2 of 4**", "Status: 🟡 **round 3 of 5**"),
    (
        "the catalog of the other testing tools: when to reach for each, one example, a link to the library's README | ⏳ round 3 |",
        "the catalog of the other testing tools: when to reach for each, one example, a link to the library's README | ✅ |",
    ),
    (
        "summary tests, the public API test, the architecture test | ⏳ round 3 |",
        "summary tests, the public API test, the architecture test | ⏳ round 4 |",
    ),
    ("`tests.yml`, badges | ⏳ round 4 |", "`tests.yml`, badges | ⏳ round 5 |"),
    ("marker batches, `create_files`, patch scripts | ⏳ round 4 |", "marker batches, `create_files`, patch scripts | ⏳ round 5 |"),
    ("what the author hands over for a new library, and what comes back | ⏳ round 4 |", "what the author hands over for a new library, and what comes back | ⏳ round 5 |"),
    ("is to be described in round 3.", "is to be described in round 4."),
    ("* **`exact_match=True` on raisers** has not been tried.\n", ""),
]

DOC_REPLACEMENTS = [
    (
        "Status: 🟡 **round 2 of 4**. Rule R7 (`exact_match`) is a proposal to be tried on the first library; everything else is settled.",
        "Status: ✅ written in round 2 and settled.",
    ),
    (
        "| R7 | 🟡 **`exact_match=True`** in raiser tests. | The default compares by substring, which pins less than it looks ([below](#what-the-comparison-really-does)). Proposed; try it on the first library. |",
        "| R7 | **Paste the whole text of the card from the raiser** and drop only the parts you cannot know (a value that changes per call). The default substring comparison is used; `exact_match=True` is not. | A text pasted whole must fit as a whole, so it is as strict as equality for everything the test claims to know; the default keeps the freedom to check only a prefix (`startswith=True`) or to cut a variable part without building helpers. |",
    ),
    (
        "| **Substring is weak** | `error_name=\"RULE_PARAM\"` passes for `RULE_PARAM_INVALID`; extra text added to a card is not noticed. | R7: `exact_match=True`. |",
        "| **Substring accepts extra text** | A card that gained a sentence still passes a test holding the old text; a partial `error_name` passes a longer one. | Paste the whole text again whenever the raiser changes (R7); when a test must prove equality or absence, use `exact_match=True` in that one call. |",
    ),
    (
        "* **R7, `exact_match=True`.** No existing suite uses it. It should work (the comparison joins a `tuple` with a space on\n  both sides), but it has not been run; the first library to adopt it confirms or reverts the rule.\n",
        "",
    ),
]


def patch(path: Path, replacements: list[tuple[str, str]]) -> None:
    text = path.read_text(encoding="utf-8")

    for old, new in replacements:
        if text.count(old) != 1:
            raise ValueError(f"Expected exactly one match in {path.name} for: {old[:70]!r}")
        text = text.replace(old, new)

    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Patched: {path.relative_to(ROOT)} ({len(replacements)} replacements)")


def main() -> None:
    patch(HUB, HUB_REPLACEMENTS)
    patch(DOC, DOC_REPLACEMENTS)


if __name__ == "__main__":
    main()

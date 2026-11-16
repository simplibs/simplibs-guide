from pathlib import Path


ROOT = Path(__file__).resolve().parent
HUB = ROOT / "readmes" / "README_GUIDE_TESTS.md"

REPLACEMENTS = [
    (
        "Status: 🟡 **round 1 of 4**",
        "Status: 🟡 **round 2 of 4**",
    ),
    (
        "`assert_exception_function`, the most used tool: raisers, validators, the wrapper for several arguments | ⏳ round 2 |",
        "`assert_exception_function`, the most used tool: raisers and every function that refuses, several and keyword arguments | ✅ |",
    ),
]


def main() -> None:
    text = HUB.read_text(encoding="utf-8")

    for old, new in REPLACEMENTS:
        if text.count(old) != 1:
            raise ValueError(f"Expected exactly one match in {HUB.name} for: {old[:60]!r}")
        text = text.replace(old, new)

    HUB.write_text(text, encoding="utf-8", newline="\n")
    print(f"Patched: {HUB.relative_to(ROOT)} ({len(REPLACEMENTS)} replacements)")


if __name__ == "__main__":
    main()

from pathlib import Path


ROOT = Path(__file__).resolve().parent
TESTS_GUIDE = ROOT / "docs" / "tests_guides" / "README_GUIDE_TESTS.md"

# For every file: a list of (old text, new text). Each old text must occur exactly once.
FILES: dict[Path, list[tuple[str, str]]] = {
    TESTS_GUIDE: [
        (
            "([README_GUIDE_WORKFLOW](README_GUIDE_WORKFLOW.md)).",
            "([README_GUIDE_WORKFLOW](../structure_guides/README_GUIDE_WORKFLOW.md)).",
        ),
        (
            "| [README_GUIDE_WORKFLOW](README_GUIDE_WORKFLOW.md) |",
            "| [README_GUIDE_WORKFLOW](../structure_guides/README_GUIDE_WORKFLOW.md) |",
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

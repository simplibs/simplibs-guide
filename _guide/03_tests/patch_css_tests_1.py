from pathlib import Path


ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "tests" / "logic" / "_helpers" / "test_build_outline.py"

OLD = '    assert outline_of(text, line_comments=False)[1] == ["1 block(s) are never closed"]\n'

NEW = OLD + '''

@pytest.mark.parametrize(
    ("text", "lines"),
    [
        (".a-#{$x;y} { b: c }", [".a-#{$x;y}"]),
        (".a-#{$x, $y} { b: c }", [".a-#{$x, $y}"]),
        (".a-#{$x;} .b { c: d }", [".a-#{$x;} .b"]),
    ],
    ids=["semicolon-inside", "comma-inside", "semicolon-then-more-header"],
)
def test_a_mark_inside_an_interpolation_does_not_split_the_header(text: str, lines: list[str]) -> None:
    assert outline_of(text) == (lines, [])
'''


def main() -> None:
    text = TARGET.read_text(encoding="utf-8")
    if text.count(OLD) != 1:
        raise ValueError(f"Expected exactly one match in {TARGET.name}.")
    TARGET.write_text(text.replace(OLD, NEW), encoding="utf-8", newline="\n")
    print(f"Patched: {TARGET.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

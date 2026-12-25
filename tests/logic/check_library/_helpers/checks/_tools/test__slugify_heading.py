import pytest

from simplibs.guide.logic.check_library._helpers.checks._tools._slugify_heading import _slugify_heading


@pytest.mark.parametrize(
    ("heading", "slug"),
    [
        pytest.param("Usage", "usage", id="a-word"),
        pytest.param("\u26a0\ufe0f Exceptions", "\ufe0f-exceptions", id="the-variation-selector-of-an-emoji-stays"),
        pytest.param("17. \u26a0\ufe0f Exceptions", "17-\ufe0f-exceptions", id="the-selector-stays-inside-a-heading-too"),
        pytest.param("Table of Contents", "table-of-contents", id="spaces-become-hyphens"),
        pytest.param("🧭 Table of Contents", "-table-of-contents", id="an-emoji-in-front-leaves-a-hyphen"),
        pytest.param("🚨 `guide/exceptions` — The One Error", "-guideexceptions--the-one-error", id="an-emoji-a-code-span-and-a-dash"),
        pytest.param("`check_library`", "check_library", id="a-code-span-keeps-its-text-and-its-underscore"),
        pytest.param("The `GuideError` class", "the-guideerror-class", id="a-code-span-inside-text"),
        pytest.param("4.8 `src/simplibs/<IMPORT>`", "48-srcsimplibsimport", id="a-placeholder-in-a-code-span-keeps-its-word"),
        pytest.param("What the checks read", "what-the-checks-read", id="lower-case"),
        pytest.param("A **bold** word", "a-bold-word", id="stars-go"),
        pytest.param("Read [the guide](docs/a.md) first", "read-the-guide-first", id="a-link-keeps-its-text"),
        pytest.param("Use <b>bold</b> text", "use-bold-text", id="an-html-tag-outside-a-code-span-goes"),
        pytest.param("Errors (of this package)", "errors-of-this-package", id="brackets-go"),
        pytest.param("Why `PureWindowsPath`?", "why-purewindowspath", id="a-question-mark-goes"),
        pytest.param("a - b", "a---b", id="a-hyphen-between-spaces-stays-three"),
        pytest.param("Čeština a ěščř", "čeština-a-ěščř", id="letters-outside-ascii-stay"),
        pytest.param("  Padded  ", "padded", id="the-text-is-cut-at-the-start-and-at-the-end"),
    ],
)
def test_the_anchor_is_the_one_github_gives(heading: str, slug: str) -> None:
    assert _slugify_heading(heading) == slug

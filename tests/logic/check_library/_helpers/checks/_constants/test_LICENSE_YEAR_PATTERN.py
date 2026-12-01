import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import LICENSE_YEAR_PATTERN


@pytest.mark.parametrize(
    ("text", "year"),
    [
        pytest.param("Copyright (c) 2026 Dalibor Sova", "2026", id="the-line-of-the-mit-licence"),
        pytest.param("MIT License\n\nCopyright (c) 1999 Someone\n", "1999", id="in-a-longer-text"),
        pytest.param("Copyright (c) 2025 A\nCopyright (c) 2026 B", "2025", id="the-first-of-two-lines"),
        pytest.param("Copyright (c) 2026-2027 A", "2026", id="a-range-gives-the-first-year"),
    ],
)
def test_the_year_is_the_group_of_the_first_match(text: str, year: str) -> None:
    match = LICENSE_YEAR_PATTERN.search(text)

    assert match is not None
    assert match.group(1) == year


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("", id="empty"),
        pytest.param("Copyright (c) 20 Someone", id="two-digits"),
        pytest.param("Copyright (c) YYYY Someone", id="a-placeholder"),
        pytest.param("copyright (c) 2026", id="lowercase"),
        pytest.param("Copyright (C) 2026", id="a-capital-c-in-brackets"),
        pytest.param("Copyright © 2026", id="the-copyright-sign"),
        pytest.param("Copyright 2026", id="no-brackets"),
        pytest.param("Copyright (c)  2026", id="two-spaces"),
    ],
)
def test_a_line_that_is_not_the_line_of_the_licence_has_no_year(text: str) -> None:
    assert LICENSE_YEAR_PATTERN.search(text) is None

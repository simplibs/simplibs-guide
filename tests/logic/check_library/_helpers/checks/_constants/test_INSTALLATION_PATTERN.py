from simplibs.guide.logic.check_library._helpers.checks._constants import INSTALLATION_PATTERN


def test_the_section_ends_at_the_next_heading_of_its_level() -> None:
    text = "## 📦 Installation\n\na\n### b\n\n## c\n"

    assert INSTALLATION_PATTERN.search(text).group(0) == "## 📦 Installation\n\na\n### b\n\n"

from simplibs.guide.logic.check_library._helpers.checks.check_links_resolve import check_links_resolve


FILES = ["README.md", "LICENSE", "docs/guide.md", "docs/img/logo.png", "docs/src/a.md", "src/simplibs/x/__init__.py"]
TEXTS = {
    "README.md": "# Title\n\n## 🧭 Table of Contents\n\n## Usage\n",
    "docs/guide.md": "# Guide\n\n## Section\n\n## Section\n",
    "docs/src/a.md": "# A\n",
}


def ids(sources: dict[str, str], texts: dict[str, str] | None = None, files: list[str] | None = None) -> list[str]:
    return [finding["id"] for finding in check_links_resolve(sources, TEXTS if texts is None else texts, FILES if files is None else files)]


def only(path: str, text: str) -> dict[str, str]:
    return {path: text}


def test_a_page_without_links_has_nothing_to_report() -> None:
    assert ids(only("README.md", "just text\n")) == []


def test_links_that_lead_somewhere_have_nothing_to_report() -> None:
    text = "[a](docs/guide.md) [b](docs/guide.md#section) [c](docs/img/logo.png) [d](LICENSE) [e](docs/src/) [f](#usage) [g](src/simplibs/x/__init__.py)\n"

    assert ids(only("README.md", text)) == []


def test_a_link_to_a_file_that_does_not_exist_is_a_finding() -> None:
    findings = check_links_resolve(only("README.md", "see\n[a](docs/nope.md)\n"), TEXTS, FILES)

    assert findings == [
        {
            "id": "link-broken:README.md",
            "check": "link-broken",
            "path": "README.md",
            "message": "1 x broken link, the first on line 2: 'docs/nope.md' (the file does not exist)",
        }
    ]


def test_a_link_to_a_folder_that_does_not_exist_is_a_finding() -> None:
    assert ids(only("README.md", "[a](nope/)")) == ["link-broken:README.md"]


def test_a_folder_that_holds_no_file_is_not_a_target() -> None:
    assert ids(only("README.md", "[a](docs/empty/)"), files=[*FILES]) == ["link-broken:README.md"]


def test_a_link_to_the_library_folder_itself_leads_somewhere() -> None:
    assert ids(only("docs/guide.md", "[up](..)")) == []


def test_a_link_that_leaves_the_library_is_a_finding_with_its_own_reason() -> None:
    findings = check_links_resolve(only("README.md", "[a](../other/README.md)"), TEXTS, FILES)

    assert findings[0]["message"] == "1 x broken link, the first on line 1: '../other/README.md' (it leaves the library folder)"


def test_a_link_to_a_heading_that_does_not_exist_is_a_finding() -> None:
    findings = check_links_resolve(only("README.md", "[a](docs/guide.md#nope)"), TEXTS, FILES)

    assert findings[0]["message"] == "1 x broken link, the first on line 1: 'docs/guide.md#nope' (the heading does not exist in that file)"


def test_a_link_to_a_heading_of_the_same_file_is_checked_too() -> None:
    assert ids(only("README.md", "[a](#usage) [b](#missing)")) == ["link-broken:README.md"]


def test_the_anchor_of_a_heading_with_an_emoji_has_the_hyphen_in_front() -> None:
    assert ids(only("README.md", "[a](#-table-of-contents) [b](#table-of-contents)")) == ["link-broken:README.md"]


def test_the_second_heading_of_the_same_name_has_its_own_anchor() -> None:
    assert ids(only("README.md", "[a](docs/guide.md#section-1)")) == []


def test_an_anchor_is_not_checked_in_a_file_that_is_not_markdown() -> None:
    assert ids(only("README.md", "[a](src/simplibs/x/__init__.py#L12)")) == []


def test_an_anchor_on_a_folder_is_not_checked() -> None:
    assert ids(only("README.md", "[a](docs/src/#anything)")) == []


def test_the_anchors_are_read_from_a_file_that_a_rule_leaves_out_of_the_check() -> None:
    texts = {**TEXTS, "docs/guide.md": "# Guide\n\n## Left Out\n"}

    assert ids(only("README.md", "[a](docs/guide.md#left-out)"), texts=texts) == []


def test_a_target_that_is_a_file_but_not_a_text_leads_somewhere() -> None:
    assert ids(only("README.md", "[a](docs/img/logo.png)"), texts={}) == []


def test_an_address_outside_the_library_and_an_empty_target_are_not_checked() -> None:
    assert ids(only("README.md", "[a](https://example.com/x) [b](mailto:a@b.cz) [c]() [d](//example.com)")) == []


def test_a_target_with_a_placeholder_of_the_skeleton_is_a_broken_link() -> None:
    findings = check_links_resolve(only("docs/src/a.md", "[a](../../README.md#@@A:cli@@) [b](@@A:errors@@)"), TEXTS, FILES)

    assert findings[0]["message"].startswith("2 x broken link, the first on line 1: '../../README.md#@@A:cli@@' (the heading does not exist")


def test_a_link_in_a_code_block_or_a_code_span_is_not_checked() -> None:
    assert ids(only("README.md", "```markdown\n[a](nope.md)\n```\n`[b](nope.md)`")) == []


def test_there_is_one_finding_per_file_with_the_count_and_the_first_link() -> None:
    findings = check_links_resolve(only("README.md", "ok\n[a](nope.md)\n[b](docs/guide.md)\n[c](nope2.md)\n"), TEXTS, FILES)

    assert len(findings) == 1
    assert findings[0]["message"] == "2 x broken link, the first on line 2: 'nope.md' (the file does not exist)"


def test_the_findings_come_in_the_order_of_the_files() -> None:
    sources = {"z.md": "[a](nope.md)", "README.md": "[a](nope.md)"}

    assert ids(sources) == ["link-broken:z.md", "link-broken:README.md"]


def test_only_markdown_files_are_searched() -> None:
    assert ids({"src/a.py": "[a](nope.md)", "docs/a.txt": "[a](nope.md)", "t.md.tmpl": "[a](nope.md)"}) == []


def test_the_target_is_looked_up_from_the_folder_of_the_file() -> None:
    assert ids(only("docs/src/a.md", "[a](../guide.md#guide) [b](guide.md)")) == ["link-broken:docs/src/a.md"]


def test_the_texts_that_were_given_are_not_changed() -> None:
    sources = {"README.md": "[a](docs/guide.md#section)"}
    before = dict(sources), dict(TEXTS), list(FILES)

    check_links_resolve(sources, TEXTS, FILES)

    assert (sources, TEXTS, FILES) == before

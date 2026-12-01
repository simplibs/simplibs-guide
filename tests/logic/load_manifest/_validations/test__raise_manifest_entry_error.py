from collections.abc import Callable

from simplibs.guide.logic.load_manifest._validations._raise_manifest_entry_error import _raise_manifest_entry_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_manifest_entry_error("a.txt", "the kind is unknown", "one of `copy`, `empty`"),
        error_name="GUIDE_MANIFEST_ENTRY_ERROR",
        what="MANIFEST.toml breaks a rule: the kind is unknown.",
        value="a.txt",
        expected="one of `copy`, `empty`",
        how_to_fix=(
            "The rules are written at the top of `MANIFEST.toml`; fix the entry named above.",
            "Reinstall the library if you did not edit the file: `pip install --force-reinstall simplibs-guide`.",
        ),
    )


def test_the_label_the_problem_and_the_expectation_come_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_manifest_entry_error("[tokens]", "the section is missing", "a table"),
        error_name="GUIDE_MANIFEST_ENTRY_ERROR",
        what="MANIFEST.toml breaks a rule: the section is missing.",
        value="[tokens]",
        expected="a table",
        how_to_fix=(
            "The rules are written at the top of `MANIFEST.toml`; fix the entry named above.",
            "Reinstall the library if you did not edit the file: `pip install --force-reinstall simplibs-guide`.",
        ),
    )

from collections.abc import Callable
from pathlib import Path

from simplibs.guide.logic.load_manifest._helpers._validations import raise_manifest_unreadable_error


def test_the_card_of_the_error(assert_card: Callable[..., None], tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"

    assert_card(
        lambda: raise_manifest_unreadable_error(path, "Invalid statement (at line 3, column 1)"),
        error_name="GUIDE_MANIFEST_UNREADABLE_ERROR",
        what="The file MANIFEST.toml cannot be read: Invalid statement (at line 3, column 1).",
        value=str(path),
        expected="a valid TOML file in UTF-8",
        how_to_fix=(
            "Open the file and fix the line that the reader names.",
            "Reinstall the library if you did not edit the file: `pip install --force-reinstall simplibs-guide`.",
        ),
    )


def test_the_reason_is_what_the_sentence_says(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_manifest_unreadable_error(Path("MANIFEST.toml"), "Permission denied"),
        error_name="GUIDE_MANIFEST_UNREADABLE_ERROR",
        what="The file MANIFEST.toml cannot be read: Permission denied.",
        value="MANIFEST.toml",
        expected="a valid TOML file in UTF-8",
        how_to_fix=(
            "Open the file and fix the line that the reader names.",
            "Reinstall the library if you did not edit the file: `pip install --force-reinstall simplibs-guide`.",
        ),
    )

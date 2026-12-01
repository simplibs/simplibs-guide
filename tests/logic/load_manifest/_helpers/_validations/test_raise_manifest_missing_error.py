from collections.abc import Callable
from pathlib import Path

from simplibs.guide.logic.load_manifest._helpers._validations import raise_manifest_missing_error


def test_the_card_of_the_error(assert_card: Callable[..., None], tmp_path: Path) -> None:
    path = tmp_path / "MANIFEST.toml"

    assert_card(
        lambda: raise_manifest_missing_error(path),
        error_name="GUIDE_MANIFEST_MISSING_ERROR",
        what="The file MANIFEST.toml of the templates does not exist.",
        value=str(path),
        expected="`MANIFEST.toml` in the folder `templates/` of the package `simplibs.guide`",
        how_to_fix=(
            "Reinstall the library: `pip install --force-reinstall simplibs-guide`.",
            "In a clone of the repository, check that `src/simplibs/guide/templates/MANIFEST.toml` is there.",
        ),
    )


def test_the_path_is_shown_as_a_text(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_manifest_missing_error(Path("MANIFEST.toml")),
        error_name="GUIDE_MANIFEST_MISSING_ERROR",
        what="The file MANIFEST.toml of the templates does not exist.",
        value="MANIFEST.toml",
        expected="`MANIFEST.toml` in the folder `templates/` of the package `simplibs.guide`",
        how_to_fix=(
            "Reinstall the library: `pip install --force-reinstall simplibs-guide`.",
            "In a clone of the repository, check that `src/simplibs/guide/templates/MANIFEST.toml` is there.",
        ),
    )

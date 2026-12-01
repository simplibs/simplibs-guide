from collections.abc import Callable
from pathlib import Path

from simplibs.guide.logic.scaffold_library._helpers._validations import raise_about_missing_error


def test_the_card_of_the_error(assert_card: Callable[..., None], tmp_path: Path) -> None:
    path = tmp_path / "files" / "ABOUT_SIMPLIBS.md.tmpl"

    assert_card(
        lambda: raise_about_missing_error(path),
        error_name="GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR",
        what="The template of the token ABOUT does not exist.",
        value=str(path),
        expected="`files/ABOUT_SIMPLIBS.md.tmpl` in the folder `templates/` of the package",
        how_to_fix=(
            "Reinstall the library: `pip install --force-reinstall simplibs-guide`.",
            "In a clone of the repository, check that the file is in `src/simplibs/guide/templates/files/`.",
        ),
    )


def test_the_path_is_shown_as_a_text(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_about_missing_error(Path("ABOUT_SIMPLIBS.md.tmpl")),
        error_name="GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR",
        what="The template of the token ABOUT does not exist.",
        value="ABOUT_SIMPLIBS.md.tmpl",
        expected="`files/ABOUT_SIMPLIBS.md.tmpl` in the folder `templates/` of the package",
        how_to_fix=(
            "Reinstall the library: `pip install --force-reinstall simplibs-guide`.",
            "In a clone of the repository, check that the file is in `src/simplibs/guide/templates/files/`.",
        ),
    )

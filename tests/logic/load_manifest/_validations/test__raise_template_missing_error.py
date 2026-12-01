from collections.abc import Callable

from simplibs.guide.logic.load_manifest._validations._raise_template_missing_error import _raise_template_missing_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_template_missing_error("files/LICENSE.tmpl"),
        error_name="GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR",
        what="A template that MANIFEST.toml lists is not in the package.",
        value="files/LICENSE.tmpl",
        expected="a file under the folder `templates/` of the package",
        how_to_fix=(
            'Write the template, or mark the entry with `status = "pending"` until it exists.',
            "Reinstall the library if you did not edit the manifest: `pip install --force-reinstall simplibs-guide`.",
        ),
    )


def test_the_source_is_the_value_whatever_it_is(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_template_missing_error("scripts/x.py.tmpl"),
        error_name="GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR",
        what="A template that MANIFEST.toml lists is not in the package.",
        value="scripts/x.py.tmpl",
        expected="a file under the folder `templates/` of the package",
        how_to_fix=(
            'Write the template, or mark the entry with `status = "pending"` until it exists.',
            "Reinstall the library if you did not edit the manifest: `pip install --force-reinstall simplibs-guide`.",
        ),
    )

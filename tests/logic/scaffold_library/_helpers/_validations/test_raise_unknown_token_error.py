from collections.abc import Callable

from simplibs.guide.logic.scaffold_library._helpers._validations import raise_unknown_token_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_unknown_token_error("NAMEE", "the template 'files/a.tmpl'", ["IMPORT", "NAME"]),
        error_name="GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR",
        what="A template uses a token that does not exist, in the template 'files/a.tmpl'.",
        value="@@NAMEE@@",
        expected="one of @@IMPORT@@, @@NAME@@",
        how_to_fix=(
            "Fix the spelling of the token in the template.",
            "Or add the token to `[tokens]` of `MANIFEST.toml` and give it a value in `plan_scaffold`.",
        ),
    )


def test_the_known_tokens_are_listed_in_the_order_they_are_given(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_unknown_token_error("X", "the target 'x'", ["B", "A", "C"]),
        error_name="GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR",
        what="A template uses a token that does not exist, in the target 'x'.",
        value="@@X@@",
        expected="one of @@B@@, @@A@@, @@C@@",
        how_to_fix=(
            "Fix the spelling of the token in the template.",
            "Or add the token to `[tokens]` of `MANIFEST.toml` and give it a value in `plan_scaffold`.",
        ),
    )

from typing import NoReturn
# Outers
from .....exceptions import GuideError


def raise_unknown_token_error(
    token: str,
    where: str,
    known: list[str],
) -> NoReturn:
    """Raise the error for a token that is not on the list.

    Args:
        token: The name between the two `@@`.
        where: What was being filled in: a template or a target.
        known: The names of the tokens that exist.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the list of the tokens that exist
    raise GuideError(
        error_name="GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR",
        what=f"A template uses a token that does not exist, in {where}.",
        value=f"@@{token}@@",
        expected="one of " + ", ".join(f"@@{name}@@" for name in known),
        how_to_fix=(
            "Fix the spelling of the token in the template.",
            "Or add the token to `[tokens]` of `MANIFEST.toml` and give it a value in `plan_scaffold`.",
        ),
    )


_DESIGN_NOTES = """
# raise_unknown_token_error — a Misspelled Token

## Purpose
The list of tokens is closed, so every `@@…@@` that is not on it is a mistake in a template. The message names the
place and the tokens that exist.
"""

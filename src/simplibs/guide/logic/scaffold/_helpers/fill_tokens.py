import re
# Outers
from .._validations import raise_unknown_token_error
# Inners
from .TOKEN_PATTERN import TOKEN_PATTERN


def fill_tokens(
    text: str,
    tokens: dict[str, str],
    where: str,
) -> str:
    """Put the values in place of the tokens of a text.

    Args:
        text: The text with tokens such as `@@NAME@@`.
        tokens: The name of each token and its value.
        where: What is being filled in, for the error message.

    Returns:
        The text with every token replaced.

    Raises:
        GuideError: If the text holds a token that is not in `tokens`.
    """

    # 1. One pass: a value is not searched for tokens again
    def replace(match: re.Match[str]) -> str:
        name = match.group(1)
        if name not in tokens:
            raise_unknown_token_error(name, where, sorted(tokens))
        return tokens[name]

    return TOKEN_PATTERN.sub(replace, text)


_DESIGN_NOTES = """
# fill_tokens — One Pass, Closed List

## Purpose
The only place where a token turns into a value. A token that is not on the list is an error, not text left in
the file: a misspelled `@@IMPROT@@` would otherwise reach a library unnoticed.
"""

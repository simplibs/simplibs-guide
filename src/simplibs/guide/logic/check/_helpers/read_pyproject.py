import tomllib
from typing import Any


def read_pyproject(
    text: str,
) -> dict[str, Any] | None:
    """Read the text of `pyproject.toml` as TOML.

    Args:
        text: The text of the file.

    Returns:
        The content, or `None` if the text is not valid TOML.
    """

    # 1. A file that cannot be read is a finding of the check, not an error of the tool
    try:
        return tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return None

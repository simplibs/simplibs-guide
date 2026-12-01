from pathlib import Path
# Inners
from .fill_tokens import fill_tokens


def build_file_content(
    entry: dict[str, str],
    templates_root: Path,
    tokens: dict[str, str],
) -> bytes:
    """Build the content of one file by the kind of its manifest entry.

    Args:
        entry: An active `[[template]]` entry (`target`, `kind`, and `source` unless the kind is `empty`).
        templates_root: The folder the source is relative to.
        tokens: The name of each token and its value.

    Returns:
        The content of the file: empty, the template as it is, or the template with the tokens filled in.

    Raises:
        GuideError: If the template uses a token that does not exist.
    """

    # 1. An empty file has no source
    kind = entry["kind"]
    if kind == "empty":
        return b""

    # 2. The template as bytes; a `copy` is exactly this
    data = (templates_root / entry["source"]).read_bytes()
    if kind == "copy":
        return data

    # 3. `tokens` and `fill` fill the tokens in; what `fill` leaves for the author is only checked later
    return fill_tokens(data.decode("utf-8"), tokens, f"the template {entry['source']!r}").encode("utf-8")


_DESIGN_NOTES = """
# build_file_content — One Kind, One Branch

## Purpose
`tokens` and `fill` are written the same way; the difference is only in what the check expects afterwards (`fill`
leaves `TODO(simplibs)` for the author). The generator does not search for them and does not touch them.
"""

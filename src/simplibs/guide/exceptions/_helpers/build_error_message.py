def build_error_message(
    error_name: str,
    what: str,
    value: object,
    expected: str | None,
    how_to_fix: tuple[str, ...],
) -> str:
    """Put the parts of an error together into the plain text the commands print.

    Args:
        error_name: The code of the error.
        what: One sentence: what happened.
        value: The value that failed, or `None` for none.
        expected: What was expected, or `None`.
        how_to_fix: Steps that help; empty for none.

    Returns:
        The text: the first line holds the code and what happened, then only the filled parts follow, one per line.
    """

    # 1. The first line: the code and what happened
    lines = [f"{error_name}: {what}"]

    # 2. The value and what was expected, when there are any
    if value is not None:
        lines.append(f"  value:      {value!r}")
    if expected:
        lines.append(f"  expected:   {expected}")

    # 3. The steps that help
    if how_to_fix:
        lines.append("  how to fix:")
        lines.extend(f"    - {step}" for step in how_to_fix)

    return "\n".join(lines)


_DESIGN_NOTES = """
# build_error_message — the Text of an Error

## Purpose
One place for the look of every message, so that all errors of the library read the same: the first line says the
code and what happened, the lines under it are indented and only the filled ones are written.

## Why `repr` for the Value
The quotes show an empty text, a space at the end and a path with a space, which a plain `print` would hide.
"""

import re


def matches_glob(
    path: str,
    pattern: str,
) -> bool:
    """Tell whether a path matches a pattern written with `*`, `?` and `**`.

    Args:
        path: The path relative to the library folder, written with `/`.
        pattern: `*` stands for any characters inside one name, `?` for one character, `**` for any folders (also none); everything else is itself.

    Returns:
        `True` when the whole path matches; `docs/**` matches every file below `docs/`, `**/*.md` every Markdown file at any depth.
    """

    # 1. A pattern is built segment by segment, so that `*` never crosses a `/`
    segments = pattern.split("/")
    last = len(segments) - 1
    expression = ""
    for index, segment in enumerate(segments):
        if segment == "**":
            expression += ".+" if index == last else "(?:[^/]+/)*"
            continue
        expression += "".join("[^/]*" if char == "*" else "[^/]" if char == "?" else re.escape(char) for char in segment)
        if index != last:
            expression += "/"

    # 2. The whole path must fit
    return re.fullmatch(expression, path) is not None


_DESIGN_NOTES = """
# matches_glob — a Pattern That Does Not Leave Its Folder

## Purpose
`fnmatch` lets `*` cross a `/`, and `Path.match` has no `**` before Python 3.13. The rules of the author need `docs/**` and `**/*.md`, so the pattern is
turned into a regular expression here, segment by segment: `*` and `?` stay inside one name, and a segment `**` stands for any number of folders.

## Not Here
A pattern that is not valid (an absolute path, `..`) is refused before it gets here, in `validate_ignore_rules`.
"""

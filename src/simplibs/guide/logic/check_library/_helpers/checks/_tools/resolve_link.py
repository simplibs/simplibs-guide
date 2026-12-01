import posixpath
import re
from urllib.parse import unquote


def resolve_link(
    source: str,
    target: str,
) -> tuple[str, str] | None:
    """Turn the target of a link into the place it points to inside the library.

    Args:
        source: The file the link stands in, relative to the library folder, written with `/`.
        target: The target as it is written, such as `../docs/a.md#heading`.

    Returns:
        The path (relative to the library folder, `` for the folder itself, starting with `..` when it leaves the folder) and the anchor (without the `#`, `` if none); `None` for an empty target and for an address outside the library (`https:`, `mailto:`, `//`).
    """

    # 1. An empty target and an address with a scheme are not looked up
    if not target or target.startswith("//") or re.match(r"[A-Za-z][A-Za-z0-9+.\-]*:", target):
        return None

    # 2. The anchor and a query go off; a target that holds only an anchor points to the same file
    address, _, anchor = target.partition("#")
    address = unquote(address.partition("?")[0])
    if not address:
        return source, unquote(anchor)

    # 3. A leading slash starts at the library folder; any other target starts at the folder of the file
    joined = address.lstrip("/") if address.startswith("/") else posixpath.join(posixpath.dirname(source), address)
    path = posixpath.normpath(joined)
    return ("" if path == "." else path), unquote(anchor)


_DESIGN_NOTES = """
# resolve_link — a Target Turned into a Place

## Purpose
The same reading as a browser on the repository page: relative to the folder of the file, `..` goes up, `%20` is a space. The answer is a path that can be looked up in the list
of the files, so the check does not have to know how a target is written.

## Outside the Folder
A target that goes up past the library folder is not cut off: the path keeps its leading `..`, and the check says that the link leaves the library.
"""

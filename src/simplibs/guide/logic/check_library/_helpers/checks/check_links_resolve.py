from collections.abc import Collection
# Outers
from ...types import Finding
from .._commons import make_finding
# Inners
from ._tools import read_heading_anchors, read_markdown_links, resolve_link


def check_links_resolve(
    searched: dict[str, str],
    all_texts: dict[str, str],
    files: Collection[str],
) -> list[Finding]:
    """Check that every link of a Markdown file points to a file, a folder or a heading that exists.

    Args:
        searched: The path and the text of the files whose links are checked: those that no rule leaves out of this check.
        all_texts: The path and the text of every text file of the folder; the target of a link may lie in a file that a rule leaves out.
        files: The path of every file of the repository, whatever its kind: an image or a script may be the target of a link.

    Returns:
        A finding `link-broken` for each Markdown file that holds a broken link, with the count and the first one: its line, its target and the reason.
    """

    # 1. What a link may point to: a file, a folder that has a file below it, or the folder itself
    file_set = set(files)
    folders = {""} | {"/".join(path.split("/")[:depth]) for path in file_set for depth in range(1, path.count("/") + 1)}
    anchors: dict[str, set[str]] = {}

    findings = []
    for path, text in searched.items():
        if not path.endswith(".md"):
            continue

        broken: list[tuple[int, str, str]] = []
        for line, target in read_markdown_links(text):
            resolved = resolve_link(path, target)
            if resolved is None:
                continue
            destination, anchor = resolved

            # 2. The place must exist, and stay in the library
            reason = None
            if destination == ".." or destination.startswith("../"):
                reason = "it leaves the library folder"
            elif destination not in file_set and destination not in folders:
                reason = "the file does not exist"

            # 3. The heading must exist in a Markdown file that was read; the anchors of a file are read once
            elif anchor and destination in all_texts and destination.endswith(".md"):
                if destination not in anchors:
                    anchors[destination] = read_heading_anchors(all_texts[destination])
                if anchor not in anchors[destination]:
                    reason = "the heading does not exist in that file"

            if reason is not None:
                broken.append((line, target, reason))

        # 4. One finding per file keeps the list short; it says how many there are and where to start
        if broken:
            line, target, reason = broken[0]
            findings.append(make_finding("link-broken", path, f"{len(broken)} x broken link, the first on line {line}: {target!r} ({reason})"))

    return findings


_DESIGN_NOTES = """
# check_links_resolve — Every Link Leads Somewhere

## Purpose
A guide or a README whose link points to a file that was renamed, or to a heading that was reworded, sends the reader nowhere. The check follows every Markdown link
of the `.md` files to the folder, and says which file holds a broken one.

## Three Sets of Files
The files whose links are checked (`searched`) are those that no rule leaves out of this check. The target may lie in a file that a rule does leave out, so its
headings are read from `all_texts`, and the existence of a target (an image, a script) is asked of `files`.

## What Is Skipped
An address outside the library (`https:`, `mailto:`), an empty target, and the anchor of a file that is not Markdown. A target that still holds a placeholder of the skeleton
(`@@A:cli@@`) is simply a broken link: that is wanted, because it finds the places that wait for the main README.
"""

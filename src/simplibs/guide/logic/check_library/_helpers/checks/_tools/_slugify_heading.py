import re


def _slugify_heading(
    heading: str,
) -> str:
    """Turn the text of a heading into the anchor that GitHub gives it.

    Args:
        heading: The text of the heading, without the `#` signs.

    Returns:
        The anchor: a link keeps its text, an HTML tag outside a code span goes, a code span keeps its text without the backticks, `*` goes, the rest is lower case, and
        everything but letters, digits, `_`, `-`, spaces and the emoji variation selector (U+FE0F) goes; the spaces become `-`.
    """

    # 1. A link keeps its text and loses its address
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip())

    # 2. A code span keeps its text (`<IMPORT>` in it is a word); an HTML tag outside a code span is not shown
    parts = re.split(r"(`[^`]*`)", text)
    text = "".join(part.strip("`") if index % 2 else re.sub(r"</?[A-Za-z][^>]*>", "", part) for index, part in enumerate(parts))

    # 3. Nothing is stripped after the removal, so an emoji in front leaves a hyphen: `🧭 Table of Contents` is `-table-of-contents`
    text = re.sub(r"[^\w\- \ufe0f]", "", text.replace("*", "").lower())
    return text.replace(" ", "-")


_DESIGN_NOTES = """
# _slugify_heading — the Anchor of a Heading

## Purpose
A link to a heading is right only when it spells the anchor that the page gives that heading. The rules are those of GitHub, where the READMEs of the system are read.

## The Hyphen in Front
The text is cut at the start before the characters go, not after. A heading that begins with an emoji therefore begins with a hyphen, as the anchors in the tables of contents
of the guides do.

## The Invisible Character of an Emoji
`⚠️`, `🛠️` and `⚙️` are a symbol followed by U+FE0F. GitHub removes the symbol and keeps U+FE0F, so the anchor of `⚠️ Exceptions`
begins with that character (`#%EF%B8%8F-exceptions` in an address). `🧭` and `📦` have no such character.

## Known Limits
Emphasis written with underscores keeps them (`_` is a word character). A heading that holds one is rare, and a link to it is then reported, not guessed.
"""

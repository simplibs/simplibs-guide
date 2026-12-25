import re
from typing import Final


PLACEHOLDER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"(?<!\(\?P)<(?!(?:br|hr|p|b|i|u|em|strong|code|pre|kbd|sub|sup|details|summary|div|span|center|img|table|tr|td|th|thead|tbody|tfoot|ul|ol|li|dl|dt|dd|h[1-6]|small|del|ins|blockquote)\b)"
    r"(?!(?:string|module|lambda|stdin|frozen|listcomp|dictcomp|setcomp|genexpr)\b)"
    r"[A-Za-z][A-Za-z0-9 _.\-]*>"
)
"""A `<PLACEHOLDER>`: a word or words in angle brackets, without a slash, an attribute, a known HTML tag or one of the names that Python itself prints in a traceback (`<string>`, `<module>`, `<frozen runpy>`). A link in angle brackets (`<https://…>`) has characters that this pattern does not allow. The name of a regex group, `(?P<name>`, is not a placeholder."""


_DESIGN_NOTES = """
# PLACEHOLDER_PATTERN — a Word in Angle Brackets

## Purpose
The templates mark the places the author fills with `<a word or words>`. The pattern takes angle brackets around
words, and refuses a slash, an attribute and the HTML tags that a README really uses (`<br>`, `<details>`, …).

## The Price
A tag that is not on the list is taken for a placeholder. The finding then asks the author to look; the tool has no
way to be told that something is meant (a rule `ignore` in `pyproject.toml` switches the check off for a file).

## Why Not Skip Code
The templates write placeholders inside backticks and code blocks themselves (`<folder>/`, `<Class>`), so skipping
code would hide a real leftover. The pattern knows instead the few names that Python prints in angle brackets
(`<string>`, `<module>`, `<lambda>`, `<stdin>`, `<frozen …>`, `<listcomp>`, `<dictcomp>`, `<setcomp>`, `<genexpr>`), which
a CHANGELOG quotes from a traceback. No template uses any of them as a placeholder.
For the same reason `<name>` right after `(?P` is left alone: it is the syntax of a named group, which a library of regular
expressions writes in its README.
"""

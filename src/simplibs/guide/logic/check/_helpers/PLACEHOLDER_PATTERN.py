import re
from typing import Final


PLACEHOLDER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"<(?!(?:br|hr|p|b|i|u|em|strong|code|pre|kbd|sub|sup|details|summary|div|span|center|img|table|tr|td|th)\b)"
    r"[A-Za-z][A-Za-z0-9 _.\-]*>"
)
"""A `<PLACEHOLDER>`: a word or words in angle brackets, without a slash, an attribute or a known HTML tag. A link in angle brackets (`<https://…>`) has characters that this pattern does not allow."""

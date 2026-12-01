# Outers
from .....logic.check_library import Finding


def format_findings(
    findings: list[Finding],
) -> list[str]:
    """Turn the findings of a check into lines of text.

    Args:
        findings: What the check found.

    Returns:
        One line with the count, then two lines per finding: its id and its message.
    """

    # 1. Nothing found has one short sentence
    if not findings:
        return ["No problems found."]

    # 2. The count, then the id and the message of every finding
    lines = [f"Found {len(findings)} problem{'s' if len(findings) != 1 else ''}:"]
    for finding in findings:
        lines.append(f"  {finding['id']}")
        lines.append(f"      {finding['message']}")

    return lines


_DESIGN_NOTES = """
# format_findings — the Words of a Check

## Purpose
The id comes first on its own line, so it can be copied into a search or a test; the sentence is under it.
"""

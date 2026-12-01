def ask_for_confirmation(
    question: str,
) -> bool:
    """Ask one yes or no question on the terminal.

    Args:
        question: The question, without the choices.

    Returns:
        `True` for `y` or `yes` (any case); everything else, and no terminal at all, is `False`.
    """

    # 1. A closed input (a pipe, a script) cannot answer, which counts as no
    try:
        answer = input(f"{question} [y/N] ")
    except EOFError:
        return False

    # 2. Only a clear yes is a yes
    return answer.strip().lower() in {"y", "yes"}


_DESIGN_NOTES = """
# ask_for_confirmation — the Default Is No

## Purpose
The command writes files, so the safe answer is the default: an empty line, a typo or a script without a terminal
does not start the writing. `--yes` is the way for a script.
"""

from pathlib import Path
# Outers
from ...types import Finding
from .._commons import make_finding


def check_namespace_has_no_init(
    root: Path,
) -> list[Finding]:
    """Check that `src/simplibs/` has no `__init__.py`.

    Args:
        root: The folder of the library.

    Returns:
        A finding `namespace-init` if the file exists, otherwise nothing.
    """

    # 1. `src/simplibs/` is a namespace shared by every library of the system
    if (root / "src" / "simplibs" / "__init__.py").exists():
        return [make_finding("namespace-init", "src/simplibs/__init__.py", "the file must not exist: `src/simplibs/` is a namespace shared by the libraries")]
    return []


_DESIGN_NOTES = """
# check_namespace_has_no_init — One File That Must Not Be There

## Purpose
With an `__init__.py` in `src/simplibs/` two libraries could not be installed side by side. The reason is in the
structure guide, chapter 2.
"""

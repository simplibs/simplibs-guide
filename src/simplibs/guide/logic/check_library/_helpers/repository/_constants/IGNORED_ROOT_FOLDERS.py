from typing import Final


IGNORED_ROOT_FOLDERS: Final[frozenset[str]] = frozenset({"dist", "build", "__DOC__"})
"""The folders that are not part of the repository only in the root of the library (`/dist/` and `/build/` in `.gitignore`)."""


_DESIGN_NOTES = """
# IGNORED_ROOT_FOLDERS — Ignored Only at the Top

## Purpose
What a build leaves (`dist`, `build`) and the internal documentation (`__DOC__`) stand in the root of the library. A
package of the same name deeper in the tree is code and is read: `simplibs-build` has `src/simplibs/build/`.
"""

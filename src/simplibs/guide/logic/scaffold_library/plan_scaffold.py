from pathlib import Path
# Outers
from ..derive_library_names import derive_name_tokens
from ..load_manifest import find_templates_root, load_manifest
# Inners
from ._helpers import build_file_content, fill_tokens, read_about_text
from .types import ScaffoldPlan


def plan_scaffold(
    folder_name: str,
    year: int,
    templates_root: Path | None = None,
) -> ScaffoldPlan:
    """Build the plan of a new library: its folders and the content of its files.

    Args:
        folder_name: The name of the library folder, `simplibs-<name>`.
        year: The year for the token `YEAR`.
        templates_root: The folder with `MANIFEST.toml` and the templates; `None` for those of the installed package.

    Returns:
        The folders and the files, with the tokens filled in, not yet written.

    Raises:
        GuideError: If the name is not valid, the manifest is broken, or a template uses a token that does not exist.
    """

    # 1. Where the templates are
    root = templates_root if templates_root is not None else find_templates_root()

    # 2. The tokens: the three shapes of the name, the year and the text of the about section
    tokens = {**derive_name_tokens(folder_name), "YEAR": str(year), "ABOUT": read_about_text(root)}

    # 3. The manifest, already checked
    manifest = load_manifest(root)

    # 4. The folders and the files, with the tokens filled in the targets as well
    folders = [fill_tokens(target, tokens, f"the folder {target!r}") for target in manifest["folders"]]
    files = {
        fill_tokens(entry["target"], tokens, f"the target {entry['target']!r}"): build_file_content(entry, root, tokens)
        for entry in manifest["templates"]
    }

    return {"folders": folders, "files": files}


_DESIGN_NOTES = """
# plan_scaffold — Everything Decided Before Anything Is Written

## Purpose
The name is checked first (a bad folder stops here), then the manifest, then every template is filled in. Only when
all of it works does a plan exist, so that writing cannot fail halfway for a reason that was known beforehand.

## Tokens
`NAME`, `IMPORT` and `UPPER` come from the folder name, `YEAR` from the caller, `ABOUT` is the text of one template
(`files/ABOUT_SIMPLIBS.md.tmpl`). The tokens are filled in one pass, so the text of `ABOUT` is never searched for tokens again.
"""

from importlib import resources
from pathlib import Path


def find_templates_root() -> Path:
    """Find the folder `templates/` of the installed package.

    Returns:
        The folder that holds `MANIFEST.toml`, `files/` and `scripts/`.
    """

    # 1. `templates` is a package, so the wheel carries it and `resources` finds it after `pip install`
    return Path(str(resources.files("simplibs.guide.templates")))


_DESIGN_NOTES = """
# find_templates_root — Where the Templates Are

## Purpose
One place that knows where the templates live, so that the commands never build the path from `__file__`.

## Why `resources`
It names the place by the package, so the code does not depend on how deep it lies. The wheel of `simplibs-guide`
is unpacked on the disk, so the result is a real folder; a package kept in a zip file would need `as_file`.
"""

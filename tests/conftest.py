"""Shared fixtures of the tests of `simplibs-guide`: the platform markers, the symlink helper, the card assertion and the small templates folders."""

import os
from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError


# ----------------------------------------------------------------------
# D: platform markers and fixtures
# ----------------------------------------------------------------------
#
# Markers (a reason in the marker makes the `-rs` summary readable):
#
#     @pytest.mark.posix_only("permission bits")      # skipped on Windows
#     @pytest.mark.revocable_permissions              # needs chmod to really take access away
#
# Fixture: symlink_or_skip(link, target, *, directory=False)

IS_WINDOWS = os.name == "nt"
IS_ROOT = hasattr(os, "geteuid") and os.geteuid() == 0


def pytest_configure(config: pytest.Config) -> None:
    """Register the platform markers, so pytest does not warn about unknown ones."""
    config.addinivalue_line("markers", "posix_only(reason): skipped on Windows")
    config.addinivalue_line("markers", "revocable_permissions: needs chmod to really take access away")


def _skip(item: pytest.Item, text: str) -> None:
    """Skip a test with a reason."""
    item.add_marker(pytest.mark.skip(reason=text))


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    """Skip the tests whose platform marker does not match the system the run is on."""
    for item in items:
        posix = item.get_closest_marker("posix_only")
        if posix and IS_WINDOWS:
            detail = f": {posix.args[0]}" if posix.args else ""
            _skip(item, f"POSIX only{detail}")

        if item.get_closest_marker("revocable_permissions"):
            if IS_WINDOWS:
                _skip(item, "Windows: permission bits cannot make a file unreadable")
            elif IS_ROOT:
                _skip(item, "Running as root: permission bits do not apply")


@pytest.fixture
def symlink_or_skip() -> Callable[..., None]:
    """Create a symlink, or skip the test where that is not allowed (Windows without Developer Mode)."""

    def create(link: Path, target: Path | str, *, directory: bool = False) -> None:
        try:
            link.symlink_to(target, target_is_directory=directory)
        except (OSError, NotImplementedError):
            pytest.skip("Symlinks are not available here (on Windows turn on Developer Mode).")

    return create


# ----------------------------------------------------------------------
# The card of an error
# ----------------------------------------------------------------------
#
# The library has no dependency, so `assert_exception_function` of `simplibs-exception` is not available here (and a
# `GuideError` is not a card of it). The raisers are tested by hand through this one fixture: the whole card, once.

@pytest.fixture
def assert_card() -> Callable[..., None]:
    """Call a raiser and compare the whole card of the `GuideError` it raises with the expected parts."""

    def check(
        call: Callable[[], object],
        *,
        error_name: str,
        what: str,
        value: object,
        expected: str | None,
        how_to_fix: tuple[str, ...],
    ) -> None:
        with pytest.raises(GuideError) as caught:
            call()
        error = caught.value
        assert error.error_name == error_name
        assert error.what == what
        assert error.value == value
        assert error.expected == expected
        assert error.how_to_fix == how_to_fix
        assert str(error).startswith(f"{error_name}: {what}")

    return check


# ----------------------------------------------------------------------
# A small templates folder
# ----------------------------------------------------------------------

@pytest.fixture
def make_templates(tmp_path: Path) -> Callable[..., Path]:
    """Build a small `templates/` folder in `tmp_path`: `make_templates(manifest_text, {"files/a.tmpl": "text"})` gives its path."""

    def make(manifest: str | None = None, files: dict[str, str | bytes] | None = None) -> Path:
        root = tmp_path / "templates"
        root.mkdir(exist_ok=True)
        if manifest is not None:
            (root / "MANIFEST.toml").write_bytes(manifest.encode("utf-8"))
        for relative, content in (files or {}).items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
        return root

    return make


SMALL_MANIFEST = """
[tokens]
NAME = "the name"
IMPORT = "the import name"
UPPER = "the upper name"
YEAR = "the year"
ABOUT = "the about text"

[[template]]
source = "files/copy.tmpl"
target = "copy.bin"
kind = "copy"

[[template]]
source = "files/tokens.tmpl"
target = "src/simplibs/@@IMPORT@@/mod.py"
kind = "tokens"

[[template]]
source = "files/fill.tmpl"
target = "docs/@@NAME@@.md"
kind = "fill"

[[template]]
target = "empty.txt"
kind = "empty"

[[template]]
source = "files/later.tmpl"
target = "later.txt"
kind = "copy"
status = "pending"

[[folder]]
target = "docs"

[[folder]]
target = "__DOC__/@@UPPER@@"
"""

SMALL_FILES: dict[str, str | bytes] = {
    "files/copy.tmpl": b"keep @@NAME@@ as it is\r\n\xff\xfe\n",
    "files/tokens.tmpl": "name=@@NAME@@ import=@@IMPORT@@ upper=@@UPPER@@ year=@@YEAR@@\n",
    "files/fill.tmpl": "# @@NAME@@\n\n@@ABOUT@@\nTODO(simplibs) write the rest\n",
    "files/ABOUT_SIMPLIBS.md.tmpl": "About text, with @@NAME@@ left alone.\n",
}


@pytest.fixture
def small_templates(make_templates: Callable[..., Path]) -> Path:
    """A templates folder with an entry of every kind, a pending entry, two folders (one with a token) and the about template."""
    return make_templates(SMALL_MANIFEST, SMALL_FILES)

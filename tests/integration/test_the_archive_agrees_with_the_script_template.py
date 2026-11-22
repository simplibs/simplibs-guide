from importlib.machinery import SourceFileLoader
from pathlib import Path
from types import ModuleType

import simplibs.guide
from simplibs.guide.logic.archive._helpers import (
    EXCLUDED_FILE_PATTERNS,
    EXCLUDED_FOLDER_PATTERNS,
    EXCLUDED_FOLDERS,
    EXCLUDED_ROOT_FILE_PATTERNS,
    EXCLUDED_ROOT_FOLDERS,
    collect_archive_files,
)

TEMPLATE = Path(simplibs.guide.__file__).parent / "templates" / "scripts" / "create_code_zip.py.tmpl"


def _load_script() -> ModuleType:
    loader = SourceFileLoader("create_code_zip_script", str(TEMPLATE))
    module = ModuleType(loader.name)
    loader.exec_module(module)
    return module


def test_the_folders_that_are_left_out_are_those_of_the_script() -> None:
    script = _load_script()

    assert script.EXCLUDED_FOLDERS == EXCLUDED_FOLDERS
    assert script.EXCLUDED_FOLDER_PATTERNS == EXCLUDED_FOLDER_PATTERNS
    assert script.EXCLUDED_ROOT_FOLDERS == EXCLUDED_ROOT_FOLDERS


def test_the_files_that_are_left_out_are_those_of_the_script() -> None:
    script = _load_script()

    assert script.EXCLUDED_FILE_PATTERNS == EXCLUDED_FILE_PATTERNS
    assert script.EXCLUDED_ROOT_FILE_PATTERNS == EXCLUDED_ROOT_FILE_PATTERNS


def test_the_same_files_are_packed_as_by_the_script(tmp_path: Path) -> None:
    for path in [
        "keep.txt",
        "src/a.py",
        "src/__pycache__/a.pyc",
        "sub/build/b.bin",
        "build/out.bin",
        "dist/a.txt",
        "src/simplibs/demo/build/c.py",
        "pkg/dist/d.py",
        "docs/readme.md",
        "__DOC__/_tools/t.py",
        "__NEW__/n.txt",
        ".git/HEAD",
        ".venv/lib/z.py",
        "demo.egg-info/PKG-INFO",
        "old.zip",
        "old.whl",
        "pkg/old.whl",
        ".env",
        ".coverage",
        ".coverage.host.1",
        "pkg/Thumbs.db",
        "_create_files1.txt",
        "sub/_create_files2.txt",
    ]:
        file = tmp_path / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("x", encoding="utf-8")

    assert collect_archive_files(tmp_path) == _load_script().collect(tmp_path)

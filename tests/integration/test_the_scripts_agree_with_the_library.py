import ast
from importlib.machinery import SourceFileLoader
from pathlib import Path
from types import ModuleType

import pytest

import simplibs.guide
from simplibs.guide.logic.archive_library._helpers._constants import (
    EXCLUDED_FILE_PATTERNS,
    EXCLUDED_FOLDER_PATTERNS,
    EXCLUDED_FOLDERS,
    EXCLUDED_ROOT_FILE_PATTERNS,
    EXCLUDED_ROOT_FILES,
    EXCLUDED_ROOT_FOLDERS,
)
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._constants import MARKER_LINE_REASON, NOT_PYTHON_REASON, NOT_TEXT_REASON
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons import MARKER_PATTERN

SCRIPTS = Path(simplibs.guide.__file__).parent / "templates" / "scripts"
ALL_SCRIPTS = ["create_files", "create_code_zip", "fix_line_endings", "create_batch", "create_bare_batch"]
PACKING_SCRIPTS = ["create_code_zip", "create_batch", "create_bare_batch"]
BATCH_SCRIPTS = ["create_batch", "create_bare_batch"]


def _load(name: str) -> ModuleType:
    loader = SourceFileLoader(f"{name}_script", str(SCRIPTS / f"{name}.py.tmpl"))
    module = ModuleType(loader.name)
    loader.exec_module(module)
    return module


# ---------------------------------------------------------------- what the packing scripts leave out


@pytest.mark.parametrize("name", PACKING_SCRIPTS)
def test_a_packing_script_leaves_out_what_the_library_leaves_out(name: str) -> None:
    script = _load(name)

    assert script.EXCLUDED_FOLDERS == EXCLUDED_FOLDERS
    assert script.EXCLUDED_ROOT_FOLDERS == EXCLUDED_ROOT_FOLDERS
    assert script.EXCLUDED_FOLDER_PATTERNS == EXCLUDED_FOLDER_PATTERNS
    assert script.EXCLUDED_FILE_PATTERNS == EXCLUDED_FILE_PATTERNS
    assert script.EXCLUDED_ROOT_FILES == EXCLUDED_ROOT_FILES
    assert script.EXCLUDED_ROOT_FILE_PATTERNS == EXCLUDED_ROOT_FILE_PATTERNS


def test_the_script_that_mends_line_ends_skips_the_folders_that_the_library_leaves_out() -> None:
    script = _load("fix_line_endings")

    assert script.SKIPPED_FOLDERS == EXCLUDED_FOLDERS
    assert script.SKIPPED_ROOT_FOLDERS == EXCLUDED_ROOT_FOLDERS


def test_the_suffix_of_the_folders_that_the_fix_script_skips_is_the_mask_of_the_library() -> None:
    script = _load("fix_line_endings")

    assert (f"*{script.SKIPPED_FOLDER_SUFFIX}",) == EXCLUDED_FOLDER_PATTERNS


# ---------------------------------------------------------------- the marker and the reasons


@pytest.mark.parametrize("name", ["create_files", *BATCH_SCRIPTS])
def test_the_marker_of_a_script_is_the_marker_of_the_library(name: str) -> None:
    script = _load(name)

    assert script.MARKER.pattern == MARKER_PATTERN.pattern
    assert script.MARKER.flags == MARKER_PATTERN.flags


@pytest.mark.parametrize("name", BATCH_SCRIPTS)
def test_the_reasons_of_a_batch_script_are_the_reasons_of_the_library(name: str) -> None:
    script = _load(name)

    assert script.NOT_TEXT_REASON == NOT_TEXT_REASON
    assert script.MARKER_LINE_REASON == MARKER_LINE_REASON


def test_the_bare_script_gives_the_reason_for_a_file_that_is_not_python_as_the_library_does() -> None:
    assert _load("create_bare_batch").NOT_PYTHON_REASON == NOT_PYTHON_REASON


# ---------------------------------------------------------------- the folder a script works in


def _default_folder_code(name: str) -> str:
    """The code of `default_folder()` without its docstring (the wording of the docstring differs on purpose: `works in` / `packs`)."""
    tree = ast.parse((SCRIPTS / f"{name}.py.tmpl").read_text(encoding="utf-8"))
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "default_folder")
    docstring = function.body[0]
    assert isinstance(docstring, ast.Expr) and isinstance(docstring.value, ast.Constant) and isinstance(docstring.value.value, str)
    return ast.dump(ast.Module(body=function.body[1:], type_ignores=[]))


@pytest.mark.parametrize("name", ALL_SCRIPTS)
def test_every_script_finds_its_folder_with_the_same_code(name: str) -> None:
    assert _default_folder_code(name) == _default_folder_code("create_files")


@pytest.mark.parametrize("name", ALL_SCRIPTS)
def test_every_script_takes_the_library_when_it_lies_in_the_doc_tools_folder(name: str, tmp_path: Path) -> None:
    library = tmp_path / "simplibs-demo"
    tools = library / "__DOC__" / "_tools"
    tools.mkdir(parents=True)
    copy = tools / f"_{name}.py"
    copy.write_bytes((SCRIPTS / f"{name}.py.tmpl").read_bytes())
    loader = SourceFileLoader(f"{name}_copy", str(copy))
    module = ModuleType(loader.name)
    module.__file__ = str(copy)
    loader.exec_module(module)

    assert module.default_folder() == library.resolve()


@pytest.mark.parametrize("name", ALL_SCRIPTS)
def test_every_script_takes_its_own_folder_when_it_lies_anywhere_else(name: str, tmp_path: Path) -> None:
    copy = tmp_path / f"_{name}.py"
    copy.write_bytes((SCRIPTS / f"{name}.py.tmpl").read_bytes())
    loader = SourceFileLoader(f"{name}_elsewhere", str(copy))
    module = ModuleType(loader.name)
    module.__file__ = str(copy)
    loader.exec_module(module)

    assert module.default_folder() == tmp_path.resolve()

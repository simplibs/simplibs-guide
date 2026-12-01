import pytest

from simplibs.guide.logic.archive_library._helpers import is_excluded_folder


@pytest.mark.parametrize(
    "name",
    [".git", ".venv", "venv", "_old", "__pycache__", ".idea", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules", "demo.egg-info", "a.b.egg-info"],
)
@pytest.mark.parametrize("in_root", [True, False])
def test_these_folders_are_left_out_in_the_root_and_deeper(name: str, in_root: bool) -> None:
    assert is_excluded_folder(name, in_root) is True


@pytest.mark.parametrize(
    "name",
    ["src", "docs", "tests", "Dist", "BUILD", "__doc__", "egg-info", "demo.egg-info.bak", "demo.EGG-INFO", "Dist", "BUILD", "_old2", "old", "_Old", "_old_", "_old.bak"],
)
@pytest.mark.parametrize("in_root", [True, False])
def test_these_folders_are_packed_in_the_root_and_deeper(name: str, in_root: bool) -> None:
    assert is_excluded_folder(name, in_root) is False


@pytest.mark.parametrize("name", ["dist", "build", "__DOC__"])
def test_the_names_of_the_root_are_left_out_in_the_root(name: str) -> None:
    assert is_excluded_folder(name, True) is True


@pytest.mark.parametrize("name", ["dist", "build"])
def test_the_names_of_the_root_are_packed_deeper_because_they_may_be_a_package_of_the_library(name: str) -> None:
    assert is_excluded_folder(name, False) is False


def test_the_doc_folder_is_packed_deeper_because_only_the_one_in_the_root_is_working_material() -> None:
    assert is_excluded_folder("__DOC__", False) is False


def test_whether_the_folder_is_in_the_root_must_be_said() -> None:
    with pytest.raises(TypeError):
        is_excluded_folder("dist")  # type: ignore[call-arg]

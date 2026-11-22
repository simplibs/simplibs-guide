import pytest

from simplibs.guide.logic.archive._helpers import is_excluded_folder


@pytest.mark.parametrize(
    "name",
    [".git", ".venv", "venv", "__DOC__", "__NEW__", "__pycache__", ".idea", ".pytest_cache", "htmlcov", "demo.egg-info", "a.b.egg-info"],
)
@pytest.mark.parametrize("in_root", [True, False])
def test_these_folders_are_left_out_in_the_root_and_deeper(name: str, in_root: bool) -> None:
    assert is_excluded_folder(name, in_root) is True


@pytest.mark.parametrize(
    "name",
    ["src", "docs", "tests", "node_modules", "Dist", "BUILD", "__doc__", "egg-info", "demo.egg-info.bak", "demo.EGG-INFO", "Dist", "BUILD"],
)
@pytest.mark.parametrize("in_root", [True, False])
def test_these_folders_are_packed_in_the_root_and_deeper(name: str, in_root: bool) -> None:
    assert is_excluded_folder(name, in_root) is False


@pytest.mark.parametrize("name", ["dist", "build"])
def test_the_names_of_the_root_are_left_out_in_the_root(name: str) -> None:
    assert is_excluded_folder(name, True) is True


@pytest.mark.parametrize("name", ["dist", "build"])
def test_the_names_of_the_root_are_packed_deeper_because_they_may_be_a_package_of_the_library(name: str) -> None:
    assert is_excluded_folder(name, False) is False


def test_whether_the_folder_is_in_the_root_must_be_said() -> None:
    with pytest.raises(TypeError):
        is_excluded_folder("dist")  # type: ignore[call-arg]

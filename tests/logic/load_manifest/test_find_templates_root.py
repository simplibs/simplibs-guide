from pathlib import Path

import pytest

from simplibs.guide import templates
from simplibs.guide.logic.load_manifest import find_templates_root


def test_it_finds_the_folder_templates_of_the_package() -> None:
    root = find_templates_root()

    assert isinstance(root, Path)
    assert root.name == "templates"
    assert root.is_dir()


def test_it_is_the_folder_of_the_package_templates() -> None:
    assert find_templates_root() == Path(templates.__file__).parent


def test_the_folder_holds_the_manifest_and_the_two_folders_of_templates() -> None:
    root = find_templates_root()

    assert (root / "MANIFEST.toml").is_file()
    assert (root / "files").is_dir()
    assert (root / "scripts").is_dir()


def test_the_path_is_absolute() -> None:
    assert find_templates_root().is_absolute()


def test_the_current_folder_does_not_change_the_answer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    before = find_templates_root()
    monkeypatch.chdir(tmp_path)

    assert find_templates_root() == before

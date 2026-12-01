from pathlib import Path

from simplibs.guide.logic.check_library._helpers.checks.check_namespace_has_no_init import check_namespace_has_no_init


def test_a_namespace_without_an_init_gives_nothing(tmp_path: Path) -> None:
    (tmp_path / "src" / "simplibs" / "demo").mkdir(parents=True)

    assert check_namespace_has_no_init(tmp_path) == []


def test_an_init_in_the_namespace_is_a_finding(tmp_path: Path) -> None:
    (tmp_path / "src" / "simplibs").mkdir(parents=True)
    (tmp_path / "src" / "simplibs" / "__init__.py").write_bytes(b"")

    assert check_namespace_has_no_init(tmp_path) == [
        {
            "id": "namespace-init:src/simplibs/__init__.py",
            "check": "namespace-init",
            "path": "src/simplibs/__init__.py",
            "message": "the file must not exist: `src/simplibs/` is a namespace shared by the libraries",
        }
    ]


def test_the_init_of_the_package_itself_is_what_a_library_has_and_is_not_reported(tmp_path: Path) -> None:
    (tmp_path / "src" / "simplibs" / "demo").mkdir(parents=True)
    (tmp_path / "src" / "simplibs" / "demo" / "__init__.py").write_bytes(b"")

    assert check_namespace_has_no_init(tmp_path) == []


def test_a_folder_without_a_source_tree_gives_nothing(tmp_path: Path) -> None:
    assert check_namespace_has_no_init(tmp_path) == []


def test_an_init_that_stands_in_the_wrong_place_is_not_the_one_looked_for(tmp_path: Path) -> None:
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "__init__.py").write_bytes(b"")

    assert check_namespace_has_no_init(tmp_path) == []

import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "guide"  # the part after `simplibs.`

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.
EXPECTED: set[str] = {
    # scaffold: make the files of a new library
    "plan_scaffold", "scaffold_library", "write_scaffold",
    "ScaffoldPlan", "ScaffoldReport",
    # check: list what is not ready for the upload
    "check_library",
    "Finding",
    # archive: pack a folder into a zip
    "archive_folder",
    "ArchiveReport",
    # batch: make the files of a batch (many files in one text), and pack a folder into one
    "plan_batch", "write_batch", "create_files",
    "BatchReport",
    "create_batch", "create_bare_batch",
    "BatchBuildReport",
    # names: the shapes of the name of a library
    "derive_name_tokens",
    # exceptions: the one error of the library
    "GuideError",
}

# Besides the public names the package shows only these sub-packages. `cli` and `templates` are there too, because
# another test may have imported them first and an import sets the name on the package.
SUBPACKAGES: set[str] = {"exceptions", "logic", "cli", "templates"}

CALLABLES: tuple[str, ...] = (
    "plan_scaffold", "scaffold_library", "write_scaffold", "check_library", "archive_folder",
    "plan_batch", "write_batch", "create_files", "create_batch", "create_bare_batch", "derive_name_tokens",
)
CLASSES: tuple[str, ...] = ("ScaffoldPlan", "ScaffoldReport", "Finding", "ArchiveReport", "BatchReport", "BatchBuildReport", "GuideError")

# No sub-package has an `__all__` of its own: the root imports the names from the domains directly.
DOMAINS: dict[str, set[str]] = {}

# The names of the root that are the very objects of a domain.
ORIGINS: dict[str, str] = {
    "plan_scaffold": "logic.scaffold_library",
    "scaffold_library": "logic.scaffold_library",
    "write_scaffold": "logic.scaffold_library",
    "ScaffoldPlan": "logic.scaffold_library",
    "ScaffoldReport": "logic.scaffold_library",
    "check_library": "logic.check_library",
    "Finding": "logic.check_library",
    "archive_folder": "logic.archive_library",
    "ArchiveReport": "logic.archive_library",
    "plan_batch": "logic.pack_and_unpack_batches",
    "write_batch": "logic.pack_and_unpack_batches",
    "create_files": "logic.pack_and_unpack_batches",
    "BatchReport": "logic.pack_and_unpack_batches",
    "create_batch": "logic.pack_and_unpack_batches",
    "create_bare_batch": "logic.pack_and_unpack_batches",
    "BatchBuildReport": "logic.pack_and_unpack_batches",
    "derive_name_tokens": "logic.derive_library_names",
    "GuideError": "exceptions",
}

# Kept in the domains on purpose: the root does not hand them out (see the notes of the root).
NOT_PUBLIC: tuple[str, ...] = ("load_manifest", "find_templates_root", "Manifest", "MANUAL_CHECKS", "run_cli", "build_parser")


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_every_public_name_has_its_origin_and_no_origin_is_left_over() -> None:
    assert set(ORIGINS) == EXPECTED


def test_the_callables_and_the_classes_are_the_public_names_and_nothing_else() -> None:
    assert set(CALLABLES) | set(CLASSES) == EXPECTED
    assert not set(CALLABLES) & set(CLASSES)


@pytest.mark.parametrize("name", NOT_PUBLIC)
def test_what_is_kept_in_the_domains_is_not_in_the_root(name: str) -> None:
    assert name not in package.__all__
    assert not hasattr(package, name)


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


def test_the_package_can_be_run_as_a_module() -> None:
    assert (Path(package.__file__).parent / "__main__.py").is_file()

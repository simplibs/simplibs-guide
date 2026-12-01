from simplibs.guide.logic.check_library._helpers.repository._constants import IGNORED_ROOT_FOLDERS


def test_the_folders_that_are_ignored_only_in_the_root() -> None:
    assert IGNORED_ROOT_FOLDERS == {"dist", "build", "__DOC__"}


def test_the_folders_cannot_be_changed() -> None:
    assert type(IGNORED_ROOT_FOLDERS) is frozenset

from simplibs.guide.logic.archive_library._helpers._constants import EXCLUDED_FOLDERS, EXCLUDED_ROOT_FOLDERS


def test_the_folders_that_are_left_out_only_in_the_root() -> None:
    assert EXCLUDED_ROOT_FOLDERS == frozenset({"dist", "build", "__DOC__"})


def test_the_folders_are_a_frozenset() -> None:
    assert isinstance(EXCLUDED_ROOT_FOLDERS, frozenset)


def test_no_name_is_in_both_lists() -> None:
    # A name in both would be left out everywhere, and the list of the root would say nothing.
    assert EXCLUDED_ROOT_FOLDERS.isdisjoint(EXCLUDED_FOLDERS)

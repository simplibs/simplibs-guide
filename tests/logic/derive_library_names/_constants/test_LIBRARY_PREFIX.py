from simplibs.guide.logic.derive_library_names._constants import LIBRARY_PREFIX


def test_the_prefix_is_simplibs_and_a_hyphen() -> None:
    assert LIBRARY_PREFIX == "simplibs-"


def test_the_prefix_is_a_text() -> None:
    assert type(LIBRARY_PREFIX) is str


def test_the_prefix_ends_with_the_hyphen_that_joins_it_to_the_name() -> None:
    assert LIBRARY_PREFIX.endswith("-")
    assert LIBRARY_PREFIX.count("-") == 1

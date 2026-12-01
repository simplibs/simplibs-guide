from simplibs.guide.logic.check_library._helpers.checks._constants import CHECKED_DOCUMENTS


def test_the_two_documents_a_reader_meets_first() -> None:
    assert CHECKED_DOCUMENTS == {"README.md", "CHANGELOG.md"}


def test_the_documents_cannot_be_changed() -> None:
    assert type(CHECKED_DOCUMENTS) is frozenset

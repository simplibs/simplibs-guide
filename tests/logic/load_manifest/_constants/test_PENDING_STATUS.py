from simplibs.guide.logic.load_manifest._constants import PENDING_STATUS


def test_the_pending_status_is_the_word_pending() -> None:
    assert PENDING_STATUS == "pending"


def test_the_pending_status_is_a_text() -> None:
    assert type(PENDING_STATUS) is str

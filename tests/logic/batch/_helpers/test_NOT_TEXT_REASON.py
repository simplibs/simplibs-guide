from simplibs.guide.logic.batch._helpers import NOT_TEXT_REASON


def test_the_reason_why_a_file_that_is_not_text_is_left_out() -> None:
    assert NOT_TEXT_REASON == "not UTF-8 text"

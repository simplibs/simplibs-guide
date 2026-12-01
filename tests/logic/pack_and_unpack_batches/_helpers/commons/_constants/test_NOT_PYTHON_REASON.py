from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._constants import NOT_PYTHON_REASON


def test_the_reason_why_a_python_file_that_cannot_be_parsed_is_left_out() -> None:
    assert NOT_PYTHON_REASON == "not valid Python"

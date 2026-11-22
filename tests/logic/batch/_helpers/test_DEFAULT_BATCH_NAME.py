from simplibs.guide.logic.batch._helpers import DEFAULT_BATCH_NAME


def test_the_batch_that_is_used_when_none_is_named() -> None:
    assert DEFAULT_BATCH_NAME == "_create_files_batch.txt"


def test_it_is_the_name_of_a_file_and_not_a_path() -> None:
    assert "/" not in DEFAULT_BATCH_NAME and "\\" not in DEFAULT_BATCH_NAME

from collections.abc import Callable

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_files._validations import raise_batch_unreadable_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_unreadable_error("/work/batch.txt", "Permission denied"),
        error_name="GUIDE_BATCH_UNREADABLE_ERROR",
        what="The batch file could not be read: Permission denied.",
        value="/work/batch.txt",
        expected="a text file in UTF-8 that can be read",
        how_to_fix=(
            "Check the rights of the file.",
            "Save the batch again as UTF-8.",
        ),
    )


def test_the_path_and_the_reason_come_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_unreadable_error("b.txt", "invalid start byte"),
        error_name="GUIDE_BATCH_UNREADABLE_ERROR",
        what="The batch file could not be read: invalid start byte.",
        value="b.txt",
        expected="a text file in UTF-8 that can be read",
        how_to_fix=(
            "Check the rights of the file.",
            "Save the batch again as UTF-8.",
        ),
    )

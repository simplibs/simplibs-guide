from collections.abc import Callable

from simplibs.guide.logic.pack_and_unpack_batches._validations import raise_batch_write_failed_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_write_failed_error("/work/lib/a.py", "Permission denied"),
        error_name="GUIDE_BATCH_WRITE_FAILED_ERROR",
        what="The disk did not let the files be written: Permission denied.",
        value="/work/lib/a.py",
        expected="a folder that can be written, with free space",
        how_to_fix=(
            "Check the rights of the folder and the free space on the disk.",
            "What was written before the error stays; run the command again, it writes the whole batch again.",
        ),
    )


def test_the_path_and_the_reason_come_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_write_failed_error("a", "No space left on device"),
        error_name="GUIDE_BATCH_WRITE_FAILED_ERROR",
        what="The disk did not let the files be written: No space left on device.",
        value="a",
        expected="a folder that can be written, with free space",
        how_to_fix=(
            "Check the rights of the folder and the free space on the disk.",
            "What was written before the error stays; run the command again, it writes the whole batch again.",
        ),
    )

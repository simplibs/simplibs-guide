from collections.abc import Callable

from simplibs.guide.logic.scaffold_library._validations import raise_write_failed_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_write_failed_error("/work/simplibs-x/LICENSE", "Permission denied"),
        error_name="GUIDE_SCAFFOLD_WRITE_FAILED_ERROR",
        what="The disk did not let the library be written: Permission denied.",
        value="/work/simplibs-x/LICENSE",
        expected="a folder that can be written, with free space",
        how_to_fix=(
            "Check the rights of the folder and the free space on the disk.",
            "What was written before the error stays; run the command again, the files that exist are skipped.",
        ),
    )


def test_the_path_and_the_reason_come_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_write_failed_error("a", "No space left on device"),
        error_name="GUIDE_SCAFFOLD_WRITE_FAILED_ERROR",
        what="The disk did not let the library be written: No space left on device.",
        value="a",
        expected="a folder that can be written, with free space",
        how_to_fix=(
            "Check the rights of the folder and the free space on the disk.",
            "What was written before the error stays; run the command again, the files that exist are skipped.",
        ),
    )

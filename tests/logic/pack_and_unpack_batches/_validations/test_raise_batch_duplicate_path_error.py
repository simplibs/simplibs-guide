from collections.abc import Callable

from simplibs.guide.logic.pack_and_unpack_batches._validations import raise_batch_duplicate_path_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_duplicate_path_error("src/a.py"),
        error_name="GUIDE_BATCH_DUPLICATE_PATH_ERROR",
        what="One path is listed twice in the batch.",
        value="src/a.py",
        expected="every path once",
        how_to_fix=("Keep one block for the path: the later block would overwrite the earlier one.",),
    )

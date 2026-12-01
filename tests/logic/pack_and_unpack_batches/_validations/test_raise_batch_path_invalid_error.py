from collections.abc import Callable

from simplibs.guide.logic.pack_and_unpack_batches._validations import raise_batch_path_invalid_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_path_invalid_error("../x", "it leaves the folder (a drive, a root or `..`)"),
        error_name="GUIDE_BATCH_PATH_INVALID_ERROR",
        what="A path of the batch cannot be used: it leaves the folder (a drive, a root or `..`).",
        value="../x",
        expected="a path relative to the folder, without a drive, a root or `..`, that names a file",
        how_to_fix=("Correct the line `# >>> path` in the batch; no file has been written.",),
    )


def test_the_reason_comes_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_path_invalid_error("docs", "a folder of that name exists"),
        error_name="GUIDE_BATCH_PATH_INVALID_ERROR",
        what="A path of the batch cannot be used: a folder of that name exists.",
        value="docs",
        expected="a path relative to the folder, without a drive, a root or `..`, that names a file",
        how_to_fix=("Correct the line `# >>> path` in the batch; no file has been written.",),
    )

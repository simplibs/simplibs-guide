from collections.abc import Callable
from pathlib import Path

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_files._validations import raise_batch_missing_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_missing_error(Path("work") / "batch.txt"),
        error_name="GUIDE_BATCH_MISSING_ERROR",
        what="The batch file does not exist.",
        value=str(Path("work") / "batch.txt"),
        expected="a text file whose files start with lines `# >>> relative/path`",
        how_to_fix=(
            "Check the name of the batch and the folder you run the command from: a relative name is taken from there.",
            "Give the batch as the argument: `simplibs-guide create-files <batch>`.",
        ),
    )


def test_the_value_is_the_path_as_text(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_missing_error(Path("other.txt")),
        error_name="GUIDE_BATCH_MISSING_ERROR",
        what="The batch file does not exist.",
        value="other.txt",
        expected="a text file whose files start with lines `# >>> relative/path`",
        how_to_fix=(
            "Check the name of the batch and the folder you run the command from: a relative name is taken from there.",
            "Give the batch as the argument: `simplibs-guide create-files <batch>`.",
        ),
    )

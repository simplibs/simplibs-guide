from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.archive._validations import raise_archive_folder_missing_error


def test_the_error_names_the_folder_and_the_way_out() -> None:
    with pytest.raises(GuideError) as info:
        raise_archive_folder_missing_error(Path("missing"))

    error = info.value
    assert error.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"
    assert error.what == "The folder to pack does not exist or is not a folder."
    assert error.value == "missing"
    assert error.expected == "the path of an existing folder"
    assert error.how_to_fix == (
        "Give the path of the folder to pack: `simplibs-guide zip <folder>`.",
        "Or run the command inside that folder, without an argument.",
    )

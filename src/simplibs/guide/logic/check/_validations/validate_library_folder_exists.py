from pathlib import Path
# Inners
from .raise_check_folder_missing_error import raise_check_folder_missing_error


def validate_library_folder_exists(
    folder: Path,
) -> None:
    """Check that the folder to check exists.

    Args:
        folder: The folder of the library.

    Raises:
        GuideError: If the path does not exist or is not a folder.
    """

    # 1. A path that is not a folder cannot be checked
    if not folder.is_dir():
        raise_check_folder_missing_error(folder)

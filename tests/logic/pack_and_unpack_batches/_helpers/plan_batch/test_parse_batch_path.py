import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._helpers.plan_batch import parse_batch_path

# Texts that are accepted, and the clean path each one becomes: `/` is the only separator of the result, the `.` parts
# and the spaces around the text are dropped, a backslash counts as a separator on every system.
ACCEPTED = [
    pytest.param("a.py", "a.py", id="a-file-in-the-folder"),
    pytest.param("src/a.py", "src/a.py", id="a-file-in-a-folder"),
    pytest.param("src/pkg/deep/a.py", "src/pkg/deep/a.py", id="deep"),
    pytest.param("./src/a.py", "src/a.py", id="a-leading-dot"),
    pytest.param("src/./a.py", "src/a.py", id="a-dot-in-the-middle"),
    pytest.param("src//a.py", "src/a.py", id="a-doubled-slash"),
    pytest.param("src\\a.py", "src/a.py", id="a-backslash"),
    pytest.param("src\\pkg/a.py", "src/pkg/a.py", id="both-separators"),
    pytest.param("  src/a.py  ", "src/a.py", id="spaces-around"),
    pytest.param("a b/c d.txt", "a b/c d.txt", id="spaces-inside"),
    pytest.param(".hidden/.env", ".hidden/.env", id="names-with-a-dot"),
    pytest.param("a/b.c.d", "a/b.c.d", id="a-name-with-dots"),
    pytest.param("..a/b..", "..a/b..", id="dots-that-are-not-a-parent"),
    pytest.param("ř/ž.txt", "ř/ž.txt", id="non-ascii"),
]

# Texts that leave the folder: a drive, a root, or `..` anywhere.
LEAVING = [
    pytest.param("../x", id="parent"),
    pytest.param("a/../b", id="parent-in-the-middle"),
    pytest.param("a/b/..", id="parent-at-the-end"),
    pytest.param("a\\..\\b", id="parent-with-backslashes"),
    pytest.param("/x", id="posix-root"),
    pytest.param("\\x", id="backslash-root"),
    pytest.param("C:/x", id="drive-and-root"),
    pytest.param("C:x", id="drive-only"),
    pytest.param("//server/share/x", id="network-share"),
    pytest.param("  ../x  ", id="parent-with-spaces"),
]

# Texts that name no file.
NO_FILE = [
    pytest.param("", id="empty"),
    pytest.param("   ", id="spaces"),
    pytest.param("\t", id="a-tab"),
    pytest.param(".", id="a-dot"),
    pytest.param("./.", id="dots"),
]


@pytest.mark.parametrize(("text", "expected"), ACCEPTED)
def test_a_path_becomes_one_clean_relative_path(text: str, expected: str) -> None:
    assert parse_batch_path(text, ()) == expected


@pytest.mark.parametrize("text", LEAVING)
def test_a_path_that_leaves_the_folder_is_refused_with_the_text_as_it_was_written(text: str) -> None:
    with pytest.raises(GuideError) as caught:
        parse_batch_path(text, ())

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.value == text
    assert caught.value.what == "A path of the batch cannot be used: it leaves the folder (a drive, a root or `..`)."


@pytest.mark.parametrize("text", NO_FILE)
def test_a_text_that_names_no_file_is_refused(text: str) -> None:
    with pytest.raises(GuideError) as caught:
        parse_batch_path(text, ())

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.value == text
    assert caught.value.what == "A path of the batch cannot be used: it names no file."


# ----------------------------------------------------------------------
# The list of the first folders
# ----------------------------------------------------------------------

@pytest.mark.parametrize("allowed", [("src", "tests"), ["src", "tests"], {"src", "tests"}, frozenset({"src", "tests"})])
def test_the_allowed_roots_may_be_any_collection(allowed: object) -> None:
    assert parse_batch_path("tests/a.py", allowed) == "tests/a.py"  # type: ignore[arg-type]


@pytest.mark.parametrize("text", ["./src/a.py", "src\\a.py", "  src/a.py"])
def test_the_first_folder_is_looked_at_after_the_cleaning(text: str) -> None:
    assert parse_batch_path(text, ("src",)) == "src/a.py"


@pytest.mark.parametrize("text", ["docs/a.py", "SRC/a.py", "srcs/a.py", "a.py", "src.py"])
def test_a_first_folder_that_is_not_on_the_list_is_refused(text: str) -> None:
    with pytest.raises(GuideError) as caught:
        parse_batch_path(text, ("src", "tests"))

    assert caught.value.error_name == "GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR"
    assert caught.value.value == text
    assert caught.value.expected == "a path that starts with one of ('src', 'tests')"


def test_an_empty_list_allows_any_first_folder() -> None:
    assert parse_batch_path("anything/a.py", []) == "anything/a.py"


def test_a_path_that_leaves_the_folder_is_refused_before_the_list_is_looked_at() -> None:
    with pytest.raises(GuideError) as caught:
        parse_batch_path("/src/a.py", ("src",))

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"


def test_a_text_that_names_no_file_is_refused_before_the_list_is_looked_at() -> None:
    with pytest.raises(GuideError) as caught:
        parse_batch_path(".", ("src",))

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"

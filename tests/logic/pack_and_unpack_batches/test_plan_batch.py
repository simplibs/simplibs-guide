import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches import plan_batch

# One text, three files: a text before the first marker, a marker with spaces after the path, an empty file,
# a line that only looks like a marker, and empty lines around the contents.
BATCH = (
    "a text before the first marker belongs to no file\n"
    "# >>> src/a.py\n"
    "print(1)\n"
    "\n"
    "\n"
    "# >>> src/pkg/py.typed\n"
    "\n"
    "# >>> docs/n.md   \n"
    "#>>> not a marker\n"
    "    indented\n"
    "\n"
    "last line\n"
    "\n"
)

# Paths that must not get through, by what is wrong with them; the batch has one valid file before the bad one.
REFUSED_PATHS = {
    "parent": "../x",
    "parent-in-the-middle": "a/../b",
    "root": "/x",
    "drive": "C:/x",
    "no-file": ".",
}


def test_every_file_of_the_batch_is_in_the_plan_in_the_order_of_the_batch() -> None:
    assert list(plan_batch(BATCH)) == ["src/a.py", "src/pkg/py.typed", "docs/n.md"]


def test_a_content_has_no_empty_lines_around_it_and_keeps_the_rest() -> None:
    plan = plan_batch(BATCH)

    assert plan["src/a.py"] == "print(1)"
    assert plan["docs/n.md"] == "#>>> not a marker\n    indented\n\nlast line"


def test_a_file_without_a_content_is_an_empty_text() -> None:
    assert plan_batch(BATCH)["src/pkg/py.typed"] == ""


def test_the_text_before_the_first_marker_is_not_a_file() -> None:
    assert "a text before the first marker belongs to no file" not in "".join(plan_batch(BATCH).values())


def test_a_path_is_written_with_slashes_and_without_dots() -> None:
    plan = plan_batch("# >>> ./src\\a.py\nx\n# >>> src/./b.py\ny\n")

    assert list(plan) == ["src/a.py", "src/b.py"]


def test_the_line_ends_of_windows_give_the_same_files_and_stay_inside_the_contents() -> None:
    plan = plan_batch(BATCH.replace("\n", "\r\n"))

    assert list(plan) == list(plan_batch(BATCH))
    assert plan["src/a.py"] == "print(1)"
    assert plan["docs/n.md"] == "#>>> not a marker\r\n    indented\r\n\r\nlast line"


@pytest.mark.parametrize("text", [pytest.param(text, id=label) for label, text in REFUSED_PATHS.items()])
def test_a_path_that_cannot_be_used_stops_the_whole_batch(text: str) -> None:
    with pytest.raises(GuideError) as caught:
        plan_batch(f"# >>> good.txt\nx\n# >>> {text}\ny\n")

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.value == text


@pytest.mark.parametrize("text", ["", "no marker here\n", "#>>> a\nx\n", " # >>> indented\nx\n", "# >>>\nx\n"])
def test_a_text_without_a_marker_line_is_refused(text: str) -> None:
    with pytest.raises(GuideError) as caught:
        plan_batch(text)

    assert caught.value.error_name == "GUIDE_BATCH_EMPTY_ERROR"


def test_a_path_listed_twice_is_refused_even_when_it_is_written_differently() -> None:
    with pytest.raises(GuideError) as caught:
        plan_batch("# >>> src/a.py\n1\n# >>> ./src\\a.py\n2\n")

    assert caught.value.error_name == "GUIDE_BATCH_DUPLICATE_PATH_ERROR"
    assert caught.value.value == "src/a.py"


def test_without_allowed_roots_any_first_folder_is_accepted() -> None:
    assert list(plan_batch("# >>> anything/a.py\nx\n# >>> b.py\ny\n")) == ["anything/a.py", "b.py"]


@pytest.mark.parametrize("allowed", [("src", "docs"), ["src", "docs"], {"src", "docs"}, frozenset({"src", "docs"})])
def test_allowed_roots_may_be_any_collection(allowed: object) -> None:
    assert list(plan_batch(BATCH, allowed_roots=allowed)) == ["src/a.py", "src/pkg/py.typed", "docs/n.md"]  # type: ignore[arg-type]


def test_a_path_outside_the_allowed_roots_is_refused() -> None:
    with pytest.raises(GuideError) as caught:
        plan_batch(BATCH, allowed_roots=("src",))

    assert caught.value.error_name == "GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR"
    assert caught.value.value == "docs/n.md"


def test_the_allowed_roots_are_the_keyword_only() -> None:
    with pytest.raises(TypeError):
        plan_batch(BATCH, ("src",))  # type: ignore[misc]

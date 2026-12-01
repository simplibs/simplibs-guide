import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest._validations._validate_folder_entry import _validate_folder_entry


@pytest.mark.parametrize("entry", [{"target": "docs"}, {"target": "__DOC__/_tools"}, {"target": "src/simplibs/@@IMPORT@@"}])
def test_an_entry_with_a_good_target_passes_and_nothing_is_returned(entry: dict[str, str]) -> None:
    assert _validate_folder_entry(entry) is None


@pytest.mark.parametrize("entry", ["docs", 5, None, ["docs"], ("target", "docs")])
def test_an_entry_that_is_not_a_table_is_refused_and_shown_as_it_is_written(entry: object) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_folder_entry(entry)

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"
    assert "a `[[folder]]` entry is not a table" in caught.value.what
    assert caught.value.value == repr(entry)


def test_an_entry_without_a_target_is_refused_and_named_with_a_question_mark() -> None:
    with pytest.raises(GuideError) as caught:
        _validate_folder_entry({})

    assert "`target` is missing or is not a text" in caught.value.what
    assert caught.value.value == "?"


def test_a_target_that_is_not_a_text_is_refused() -> None:
    with pytest.raises(GuideError) as caught:
        _validate_folder_entry({"target": 5})

    assert "`target` is missing or is not a text" in caught.value.what
    assert caught.value.value == "5"


@pytest.mark.parametrize("target", ["", "/docs", "../docs", "a\\b", "C:/docs"])
def test_a_target_that_is_not_a_safe_path_is_refused(target: str) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_folder_entry({"target": target})

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"
    assert caught.value.value == target

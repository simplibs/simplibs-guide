import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.derive_library_names._validations import validate_library_folder_name


ACCEPTED = [
    "simplibs-a",
    "simplibs-anchor",
    "simplibs-extractor-html",
    "simplibs-a-1",
    "simplibs-x9",
    "simplibs-match",
    "simplibs-print",
    "simplibs-async-tools",
]

# folder -> the error_name of the first rule it breaks
REFUSED = [
    pytest.param("extractor", "GUIDE_NAMES_MISSING_PREFIX_ERROR", id="no-prefix"),
    pytest.param("", "GUIDE_NAMES_MISSING_PREFIX_ERROR", id="empty"),
    pytest.param("Simplibs-abc", "GUIDE_NAMES_MISSING_PREFIX_ERROR", id="capital-s"),
    pytest.param(None, "GUIDE_NAMES_MISSING_PREFIX_ERROR", id="None"),
    pytest.param(5, "GUIDE_NAMES_MISSING_PREFIX_ERROR", id="int"),
    pytest.param(b"simplibs-abc", "GUIDE_NAMES_MISSING_PREFIX_ERROR", id="bytes"),
    pytest.param("simplibs-", "GUIDE_NAMES_INVALID_NAME_ERROR", id="empty-name"),
    pytest.param("simplibs-Abc", "GUIDE_NAMES_INVALID_NAME_ERROR", id="capital"),
    pytest.param("simplibs-a_b", "GUIDE_NAMES_INVALID_NAME_ERROR", id="underscore"),
    pytest.param("simplibs-a--b", "GUIDE_NAMES_INVALID_NAME_ERROR", id="doubled-hyphen"),
    pytest.param("simplibs-a-", "GUIDE_NAMES_INVALID_NAME_ERROR", id="ends-with-a-hyphen"),
    pytest.param("simplibs-1a", "GUIDE_NAMES_INVALID_NAME_ERROR", id="begins-with-a-digit"),
    pytest.param("simplibs-abc\n", "GUIDE_NAMES_INVALID_NAME_ERROR", id="trailing-newline"),
    pytest.param("simplibs-class", "GUIDE_NAMES_KEYWORD_NAME_ERROR", id="keyword-class"),
    pytest.param("simplibs-async", "GUIDE_NAMES_KEYWORD_NAME_ERROR", id="keyword-async"),
    pytest.param("simplibs-lambda", "GUIDE_NAMES_KEYWORD_NAME_ERROR", id="keyword-lambda"),
]


@pytest.mark.parametrize("folder", ACCEPTED)
def test_a_good_name_passes_and_nothing_is_returned(folder: str) -> None:
    assert validate_library_folder_name(folder) is None


@pytest.mark.parametrize(("folder", "error_name"), REFUSED)
def test_a_bad_name_is_refused_with_the_error_of_the_rule_it_breaks(folder: object, error_name: str) -> None:
    with pytest.raises(GuideError) as caught:
        validate_library_folder_name(folder)  # type: ignore[arg-type]

    assert caught.value.error_name == error_name


def test_the_rules_are_gone_through_in_the_order_prefix_shape_keyword() -> None:
    with pytest.raises(GuideError) as prefix_first:
        validate_library_folder_name("Class")
    with pytest.raises(GuideError) as shape_before_keyword:
        validate_library_folder_name("simplibs-Class")
    with pytest.raises(GuideError) as keyword_last:
        validate_library_folder_name("simplibs-class")

    assert prefix_first.value.error_name == "GUIDE_NAMES_MISSING_PREFIX_ERROR"
    assert shape_before_keyword.value.error_name == "GUIDE_NAMES_INVALID_NAME_ERROR"
    assert keyword_last.value.error_name == "GUIDE_NAMES_KEYWORD_NAME_ERROR"


def test_the_error_names_the_value_the_rule_looked_at() -> None:
    with pytest.raises(GuideError) as missing_prefix:
        validate_library_folder_name("extractor")
    with pytest.raises(GuideError) as invalid_name:
        validate_library_folder_name("simplibs-Abc")
    with pytest.raises(GuideError) as keyword_name:
        validate_library_folder_name("simplibs-class")

    assert missing_prefix.value.value == "extractor"     # the whole folder name
    assert invalid_name.value.value == "Abc"             # only the part after the prefix
    assert keyword_name.value.value == "class"

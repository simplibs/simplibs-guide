import pytest

from simplibs.guide.logic.check._helpers import is_working_file


@pytest.mark.parametrize(
    "target",
    [
        pytest.param("_create_files.py", id="the-script"),
        pytest.param("_create_files_batch.txt", id="the-batch"),
        pytest.param("_create_files_2.txt", id="a-numbered-batch"),
        pytest.param("_create_files", id="the-bare-prefix"),
        pytest.param("__DOC__/notes.md", id="a-file-in-doc"),
        pytest.param("__DOC__/_tools/_create_code_zip.py", id="a-file-deeper-in-doc"),
        pytest.param("__DOC__/", id="the-folder-doc-with-its-slash"),
    ],
)
def test_the_working_files_of_the_structure_guide(target: str) -> None:
    assert is_working_file(target) is True


@pytest.mark.parametrize(
    "target",
    [
        pytest.param("", id="empty"),
        pytest.param("README.md", id="the-readme"),
        pytest.param("create_files.py", id="no-underscore"),
        pytest.param("src/_create_files.py", id="the-script-below-the-root"),
        pytest.param("docs/_create_files_batch.txt", id="a-batch-below-the-root"),
        pytest.param("tests/__DOC__/a.md", id="doc-below-the-root"),
        pytest.param("__DOC__", id="a-file-named-doc"),
        pytest.param("__DOC_/a.md", id="a-folder-that-is-nearly-doc"),
        pytest.param("__doc__/a.md", id="doc-in-lowercase"),
        pytest.param("_Create_files.py", id="another-case"),
    ],
)
def test_everything_else_is_a_file_of_the_repository(target: str) -> None:
    assert is_working_file(target) is False

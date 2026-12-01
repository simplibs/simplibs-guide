import pytest

from simplibs.guide.logic.check_library._helpers._commons import is_working_file


@pytest.mark.parametrize(
    "target",
    [
        pytest.param("_create_files.py", id="the-script"),
        pytest.param("_create_files_batch.txt", id="the-batch"),
        pytest.param("_create_files_test.txt", id="the-trial-file"),
        pytest.param("_create_code_zip.py", id="the-zip-script"),
        pytest.param("_fix_line_endings.py", id="the-fix-script"),
        pytest.param("_create_batch.py", id="the-batch-script"),
        pytest.param("_create_bare_batch.py", id="the-bare-batch-script"),
        pytest.param("library_batch.txt", id="a-batch-by-the-mask"),
        pytest.param("library_bare_batch.txt", id="a-bare-batch-by-the-mask"),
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
        pytest.param("_create_files_2.txt", id="a-numbered-batch-is-no-working-file-any-more"),
        pytest.param("_create_files", id="the-bare-prefix-is-no-working-file-any-more"),
        pytest.param("_create_files.py.bak", id="a-name-that-only-starts-like-a-tool"),
        pytest.param("docs/_create_files_test.txt", id="the-trial-file-below-the-root"),
        pytest.param("sub/library_batch.txt", id="a-batch-below-the-root"),
        pytest.param("library_batch.txt.bak", id="a-name-that-only-starts-like-a-batch"),
    ],
)
def test_everything_else_is_a_file_of_the_repository(target: str) -> None:
    assert is_working_file(target) is False

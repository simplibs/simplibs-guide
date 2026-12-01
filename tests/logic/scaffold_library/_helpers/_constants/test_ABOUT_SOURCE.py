from simplibs.guide.logic.scaffold_library._helpers._constants import ABOUT_SOURCE


def test_the_about_template_is_in_the_folder_files() -> None:
    assert ABOUT_SOURCE == "files/ABOUT_SIMPLIBS.md.tmpl"


def test_the_source_is_written_with_a_slash_as_the_sources_of_the_manifest_are() -> None:
    assert "\\" not in ABOUT_SOURCE

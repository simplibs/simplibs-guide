from .validate_manifest_data import validate_manifest_data


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                       | Type     | Description                                                                                                        |
| :------------------------------ | :------- | :----------------------------------------------------------------------------------------------------------------- |
| `_raise_manifest_entry_error`   | Function | Raise the error for a section or an entry of the manifest that breaks a rule. Not exported.                        |
| `_raise_template_missing_error` | Function | Raise the error for a source of an active entry that does not exist. Not exported.                                 |
| `_validate_folder_entry`        | Function | Check one `[[folder]]` entry. Not exported.                                                                        |
| `validate_manifest_data`        | Function | Check the whole manifest: its sections, every entry, and that no target is written twice.                          |
| `_validate_relative_path`       | Function | Check that the `target` or the `source` of an entry is a relative path that stays inside its folder. Not exported. |
| `_validate_template_entry`      | Function | Check one `[[template]]` entry. Not exported.                                                                      |
| `_constants`                    | Folder   | The fixed values used here; not exported.                                                                          |
"""

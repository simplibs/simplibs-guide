from .raise_manifest_entry_error import raise_manifest_entry_error
from .raise_manifest_missing_error import raise_manifest_missing_error
from .raise_manifest_unreadable_error import raise_manifest_unreadable_error
from .raise_template_missing_error import raise_template_missing_error
from .validate_manifest_data import validate_manifest_data


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks of the manifest and the errors they raise. Nothing here leaves the library.

## Internal Components Registry

| Component                       | Type     | Description                                                          |
| :------------------------------ | :------- | :------------------------------------------------------------------- |
| `validate_manifest_data`        | Function | Checks the whole manifest: the sections, every entry, the targets.   |
| `validate_template_entry`       | Function | Checks one `[[template]]` entry (not exported).                      |
| `validate_folder_entry`         | Function | Checks one `[[folder]]` entry (not exported).                        |
| `validate_relative_path`        | Function | Checks that a `target` or a `source` is a relative path (not exported). |
| `raise_manifest_missing_error`  | Function | The file `MANIFEST.toml` does not exist.                             |
| `raise_manifest_unreadable_error` | Function | The file cannot be read as TOML.                                   |
| `raise_manifest_entry_error`    | Function | A section or an entry breaks a rule of the manifest.                 |
| `raise_template_missing_error`  | Function | The source of an active entry does not exist.                        |
"""

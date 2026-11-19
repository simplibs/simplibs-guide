"""Balíček pro simplibs-regex: audit testing nástrojů (dávka 2, jen dokumentace).

    python apply.py <cesta k repozitáři simplibs-regex> [--dry-run]

Změna kódu žádná: v assert_pattern.py se opravily jen design notes (přesné tvrzení o závislosti na pytestu).
Pokud nechcete kvůli tomu vydávat verzi, smažte dva řádky `e.bump_version` a `e.changelog` dole
(a případně nechte jen kopii souboru).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _engine import Engine  # noqa: E402

# --- nastavení vydání ---------------------------------------------------------------------------
OLD_VERSION = "0.4.0"
NEW_VERSION = "0.4.1"
RELEASE_DATE = "2026-11-17"
# -------------------------------------------------------------------------------------------------

CHANGELOG_ENTRY = f"""
## [{NEW_VERSION}] - {RELEASE_DATE}

### 📋 Improved

* **`assert_pattern` design notes**: the claim that the helper adds no test-framework dependency was
  not literally true. `maybe_subtest` comes from `simplibs.exception.testing`, whose package imports
  `pytest`, so importing the helper needs pytest installed (a test run always has it). The notes now
  say so, including the rule that the runtime package of `simplibs-regex` must never import
  `simplibs.regex.testing`. The code is unchanged.
"""

if __name__ == "__main__":
    e = Engine("simplibs-regex", Path(__file__).resolve().parent)
    e.copy_files()
    e.bump_version(OLD_VERSION, NEW_VERSION)
    e.changelog(NEW_VERSION, CHANGELOG_ENTRY)
    e.finish()

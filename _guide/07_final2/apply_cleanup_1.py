#!/usr/bin/env python3
"""apply_cleanup_1.py: the first tidy-up of docs/ in simplibs-guide.

What it does (each step is skipped when it is already done):

  1. README_MAIN: the newer README_MAIN.md.template (with the @@ tokens) becomes
     README_MAIN.md.tmpl, and the older .tmpl and the .template are replaced by it.
  2. docs/structure/tools/*.tmpl move to docs/structure/templates/scripts/
     (the name `tools` collides with src/simplibs/guide/tools).
  3. docs/structure/MANIFEST.toml: the old sources (structure_guides/..., readme_guides/...,
     tests_guides/..., the `.template` endings) become the current paths with `.tmpl`.

Rules it keeps:
  * Every text to be replaced must be found exactly once. Nothing is written
    until every check passes.
  * --dry-run only reports.
  * The line endings (LF or CRLF) of the files are kept: only the bytes of the
    replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_cleanup_1.py --dry-run
    python apply_cleanup_1.py
    python apply_cleanup_1.py --root path/to/simplibs-guide
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# --- 1. README_MAIN ----------------------------------------------------------
MAIN_DIR = "docs/readme/templates/main_readmes"
MAIN_NEW = f"{MAIN_DIR}/README_MAIN.md.template"   # the newer one, with tokens
MAIN_OLD = f"{MAIN_DIR}/README_MAIN.md.tmpl"       # the older one, without tokens
MAIN_TOKEN = "@@NAME@@"                            # only the newer one has it

# --- 2. tools -> templates/scripts ---------------------------------------------
MOVES = [
    ("docs/structure/tools/create_files.py.tmpl", "docs/structure/templates/scripts/create_files.py.tmpl"),
    ("docs/structure/tools/patch.py.tmpl",        "docs/structure/templates/scripts/patch.py.tmpl"),
]
OLD_DIRS_TO_REMOVE = ["docs/structure/tools"]

# --- 3. MANIFEST.toml ----------------------------------------------------------
MANIFEST = "docs/structure/MANIFEST.toml"
MANIFEST_EDITS = [
    ("structure_guides/templates/.gitignore.template",     "structure/templates/.gitignore.tmpl"),
    ("structure_guides/templates/.gitattributes.template", "structure/templates/.gitattributes.tmpl"),
    ("structure_guides/templates/LICENSE.template",        "structure/templates/LICENSE.tmpl"),
    ("structure_guides/templates/tests.yml.template",      "structure/templates/tests.yml.tmpl"),
    ("structure_guides/templates/pyproject.toml.template", "structure/templates/pyproject.toml.tmpl"),
    ("structure_guides/templates/CHANGELOG.md.template",   "structure/templates/CHANGELOG.md.tmpl"),
    ("structure_guides/templates/__init__.py.template",    "structure/templates/__init__.py.tmpl"),
    ("readme_guides/main_readmes/README_MAIN.md.template", "readme/templates/main_readmes/README_MAIN.md.tmpl"),
    ("tests_guides/templates/test_public_api.template.py", "tests/templates/test_public_api.py.tmpl"),
    ("the whole content of readme_guides/main_readmes/ABOUT_SIMPLIBS.md, unchanged",
     "the whole content of readme/templates/main_readmes/ABOUT_SIMPLIBS.md.tmpl, unchanged"),
]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="folder that contains docs/ (default: the current one)")
    ap.add_argument("--dry-run", action="store_true", help="only report, write nothing")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not (root / "docs").is_dir():
        print(f"ERROR: there is no docs/ folder in {root}", file=sys.stderr)
        return 2

    problems: list[str] = []
    plan: list[tuple[str, object]] = []   # (description, action)

    def p(rel: str) -> Path:
        return root / rel

    # ---- 1. README_MAIN: check and plan ----
    new_p, old_p = p(MAIN_NEW), p(MAIN_OLD)
    if new_p.exists():
        if MAIN_TOKEN.encode() not in new_p.read_bytes():
            problems.append(f"{MAIN_NEW}: the token {MAIN_TOKEN} is missing, it is not the newer file")
        elif old_p.exists() and MAIN_TOKEN.encode() in old_p.read_bytes():
            problems.append(f"{MAIN_OLD}: it already has the token, the two files are not as expected")
        else:
            plan.append((f"README_MAIN: {MAIN_NEW} replaces {MAIN_OLD} (the .template ending goes)",
                         ("replace", new_p, old_p)))
    else:
        print(f"skip: README_MAIN (no {MAIN_NEW}, it looks done)")

    # ---- 2. moves: check and plan ----
    for src, dst in MOVES:
        s, d = p(src), p(dst)
        if s.exists() and d.exists():
            problems.append(f"{src} and {dst} both exist")
        elif s.exists():
            plan.append((f"move {src} -> {dst}", ("move", s, d)))
        elif d.exists():
            print(f"skip: {src} (already at {dst})")
        else:
            problems.append(f"neither {src} nor {dst} exists")

    # ---- 3. MANIFEST: check and plan ----
    mf = p(MANIFEST)
    if not mf.exists():
        problems.append(f"{MANIFEST} does not exist")
    else:
        text = mf.read_bytes().decode("utf-8")
        edits = []
        for old, new in MANIFEST_EDITS:
            n_old, n_new = text.count(old), text.count(new)
            if n_old == 1:
                edits.append((old, new))
            elif n_old == 0 and n_new >= 1:
                print(f"skip: MANIFEST already has {new}")
            else:
                problems.append(f"{MANIFEST}: the text '{old}' was found {n_old}x (expected 1)")
        if edits:
            plan.append((f"MANIFEST.toml: {len(edits)} path(s) rewritten", ("edit", mf, edits)))

    # ---- report ----
    if problems:
        print("\nNothing was written. Problems:")
        for x in problems:
            print("  -", x)
        return 1

    if not plan:
        print("\nNothing to do: everything is already in place.")
        return 0

    print("\nPlanned changes:")
    for desc, _ in plan:
        print("  *", desc)

    if args.dry_run:
        print("\n--dry-run: nothing was written.")
        return 0

    # ---- apply ----
    for _, act in plan:
        kind = act[0]
        if kind == "replace":
            _, src, dst = act
            data = src.read_bytes()
            dst.write_bytes(data)
            src.unlink()
        elif kind == "move":
            _, src, dst = act
            dst.parent.mkdir(parents=True, exist_ok=True)
            src.rename(dst)
        elif kind == "edit":
            _, path, edits = act
            text = path.read_bytes().decode("utf-8")
            for old, new in edits:
                text = text.replace(old, new)
            path.write_bytes(text.encode("utf-8"))

    for rel in OLD_DIRS_TO_REMOVE:
        d = p(rel)
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
            print(f"removed the empty folder {rel}/")

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

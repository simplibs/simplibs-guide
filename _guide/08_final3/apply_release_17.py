#!/usr/bin/env python3
"""apply_release_17.py - release guide and the tests badge (step 8).

The decisions 5a are written into the text: the annotated tag and the form of the commit messages are
no longer "open questions"; a badge that says *no status* is explained in the release guide and in the
structure guide (4.4).

Independent of the other scripts. Usage:  python apply_release_17.py [--root docs] [--dry-run]
"""
import argparse, sys
from pathlib import Path

RULES = [('structure/README_GUIDE_RELEASE.md', '* **Before `git add .` look at `git status`:**', '* **The message** `chore: initial release of simplibs-<NAME> v0.1.0` (later `chore: bump to X.Y.Z`) is the form the author uses: a type, a colon and a short sentence. Any other short form does, when the libraries keep the same one.\n* **Before `git add .` look at `git status`:**', 1),
    ('structure/README_GUIDE_RELEASE.md', 'Then on GitHub: *Releases* → *Draft a new release*', 'An annotated tag (`-a`) remembers who made it and when. A plain `git tag vX.Y.Z` works as well, but the libraries keep one form.\n\nThen on GitHub: *Releases* → *Draft a new release*', 1),
    ('structure/README_GUIDE_RELEASE.md', '* **The badges of the README:** the PyPI badge shows the new version, and the `tests` badge is green.', '* **The badges of the README:** the PyPI badge shows the new version, and the `tests` badge is green. A badge that says *no status* means that the workflow has not run on `main` yet, or that the file is not called `tests.yml`.', 1),
    ('structure/README_GUIDE_RELEASE.md', "* **The tag:** the first-release itinerary made a plain tag (`git tag v0.1.0`) and the author's short notes make an annotated one (`git tag -a … -m …`). The guide uses the annotated one; the author has not confirmed it.\n* **Commit messages:** `chore: initial release of … vX.Y.Z` and `chore: bump to X.Y.Z` are taken from the author's notes; whether they are a rule is not decided.\n", '', 1),
    ('structure/README_GUIDE_STRUCTURE.md', '* **The matrix and the Python version are one decision.**', '* **A badge that says *no status*** means that the workflow has not run on `main` yet, or that the file is not called `tests.yml`. Push the workflow first and look at the badge after the first run.\n* **The matrix and the Python version are one decision.**', 1)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="docs" if Path("docs").is_dir() else ".")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    root = Path(a.root)
    texts, crlf, problems, plan = {}, {}, [], []
    for f, old, new, cnt in RULES:
        p = root / f
        if not p.is_file():
            problems.append(f"missing file: {f}"); continue
        if f not in texts:
            raw = p.read_bytes().decode("utf-8")
            crlf[f] = "\r\n" in raw
            texts[f] = raw.replace("\r\n", "\n")
        t = texts[f]; n = t.count(old)
        if n == 0:
            if new in t: plan.append(f"skip (already done): {f}: {old[:50]!r}")
            else: problems.append(f"not found: {f}: {old[:70]!r}")
            continue
        if old in new and new in t:  # the new text contains the old one: already applied
            plan.append(f"skip (already done): {f}: {old[:50]!r}"); continue
        if cnt is not None and n != cnt:
            problems.append(f"{f}: expected {cnt}x, found {n}x: {old[:60]}"); continue
        texts[f] = t.replace(old, new); plan.append(f"{n}x {f}: {old[:45]} -> {new[:45]}")
    print("\n".join(plan))
    if problems:
        print("\nNOTHING WRITTEN, problems:"); print("\n".join(problems)); return 1
    if a.dry_run: print("\n--dry-run: nothing written"); return 0
    for f, t in texts.items():
        p = root / f
        out = t.replace("\n", "\r\n") if crlf[f] else t
        if p.read_bytes().decode("utf-8") != out: p.write_bytes(out.encode("utf-8"))
    print("\ndone"); return 0

if __name__ == "__main__": sys.exit(main())

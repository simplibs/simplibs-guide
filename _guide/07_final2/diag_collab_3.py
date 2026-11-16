#!/usr/bin/env python3
"""diag_collab_3.py: shows WHY apply_collab_3.py did not find some of its texts. It writes nothing.

Put it next to apply_collab_3.py (in the root of simplibs-guide) and run:
    python diag_collab_3.py

For every text that is not found (and is not already replaced) it prints the closest line of your file
and the exact difference, character by character. All non-ASCII characters are printed as \\u escapes,
so an emoji that only looks the same, a missing invisible character or a different dash can be seen.
"""

from __future__ import annotations

import difflib
import sys
import unicodedata
from pathlib import Path

import apply_collab_3 as collab

ROOT = Path(__file__).resolve().parent


def name(ch: str) -> str:
    try:
        return unicodedata.name(ch)
    except ValueError:
        return "?"


def show_difference(old_line: str, file_line: str) -> None:
    matcher = difflib.SequenceMatcher(None, old_line, file_line, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        wanted, found = old_line[i1:i2], file_line[j1:j2]
        print(f"      {tag}: the script expects {ascii(wanted)}, the file has {ascii(found)}")
        for ch in found:
            if ord(ch) > 127 or ch in "\r\t":
                print(f"         file character U+{ord(ch):04X} {name(ch)}")
        for ch in wanted:
            if ord(ch) > 127:
                print(f"         script character U+{ord(ch):04X} {name(ch)}")


def main() -> int:
    for relative in (collab.WF, collab.CG):
        path = ROOT / relative
        if not path.exists():
            print(f"MISSING FILE: {relative}")
            continue

        raw = path.read_bytes()
        text = raw.decode("utf-8")
        crlf, lf_only = raw.count(b"\r\n"), raw.count(b"\n") - raw.count(b"\r\n")
        eol = "\r\n" if "\r\n" in text else "\n"
        print(f"\n{relative}: {len(text.splitlines())} lines, CRLF endings: {crlf}, LF-only endings: {lf_only}"
              + ("  <- MIXED" if crlf and lf_only else ""))

        problems = 0
        for old, new in collab.EDITS[relative]:
            old_e, new_e = old.replace("\n", eol), new.replace("\n", eol)
            found = text.count(old_e)
            if found == 1 or (new_e and new_e in text and (old_e in new_e or found == 0)):
                continue
            problems += 1
            print(f"\n  NOT FOUND ({found}x): {ascii(old[:80])}")
            lines = text.split("\n")
            for number, old_line in enumerate(old.split("\n")[:3], 1):
                if not old_line.strip():
                    continue
                best = difflib.get_close_matches(old_line, [l.rstrip("\r") for l in lines], n=1, cutoff=0.4)
                if not best:
                    print(f"    line {number} of the text: nothing similar in the file")
                    continue
                at = [l.rstrip("\r") for l in lines].index(best[0]) + 1
                if best[0] == old_line:
                    print(f"    line {number} of the text: found as line {at} of the file (identical)")
                else:
                    print(f"    line {number} of the text: closest is line {at} of the file")
                    show_difference(old_line, best[0])
        if not problems:
            print("  every text is found or already replaced")

    return 0


if __name__ == "__main__":
    sys.exit(main())

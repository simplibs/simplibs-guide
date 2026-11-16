"""Check ALL links of a simplibs repository's READMEs, including what check_docs.py skips.

Usage (from the repository root):

    python check_links.py --slug path

What it checks (it extends check_docs.py, it does not replace it):

1. README files are found RECURSIVELY under docs/ (check_docs.py looks only at docs/README_*.md,
   so a layout like docs/logic/ or docs/validators/ is invisible to it).
2. Absolute GitHub links  https://github.com/simplibs/simplibs-<slug>/blob/main/<path>#anchor
   are mapped to the local file and checked (check_docs.py skips every http/https link, so
   the links from the main README to the helper READMEs were never verified).
3. Relative links and in-page anchors, exactly as check_docs.py does.

`LICENSE` is reported when it is missing from the checked folder.
Exit code: 0 when everything is in order, 1 otherwise.
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path


def github_slug(heading: str) -> str:
    text = heading.strip().lower().replace("`", "")
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def headings_of(path: Path) -> set[str]:
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence or not re.match(r"#{1,6} ", line):
            continue
        slug = github_slug(line.lstrip("#"))
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


def links_of(path: Path) -> list[str]:
    targets: list[str] = []
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            targets += re.findall(r"\]\(([^)\s]+)\)", line)
    return targets


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--slug", required=True, help="the library name after 'simplibs-', e.g. path")
    parser.add_argument("--root", default=".", help="the repository root (default: current folder)")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    readmes = [root / "README.md", *sorted((root / "docs").rglob("README_*.md"))]
    problems: list[str] = []
    for path in readmes:
        if not path.exists():
            problems.append(f"{path.relative_to(root)} is missing")
    readmes = [p for p in readmes if p.exists()]
    if not (root / "LICENSE").exists():
        problems.append("LICENSE is missing from the repository root")

    anchors = {p.resolve(): headings_of(p) for p in readmes}
    absolute = re.compile(rf"https://github\.com/simplibs/simplibs-{re.escape(args.slug)}/blob/main/(.*)")
    counts = {"in-page": 0, "relative": 0, "absolute (GitHub)": 0}

    for path in readmes:
        name = path.relative_to(root).as_posix()
        for target in links_of(path):
            if target.startswith("mailto:"):
                continue
            if target.startswith(("http://", "https://")):
                match = absolute.match(target)
                if not match:
                    continue
                counts["absolute (GitHub)"] += 1
                file_part, _, anchor = match.group(1).partition("#")
                destination = (root / file_part).resolve()
                where = "absolute"
            else:
                file_part, _, anchor = target.partition("#")
                counts["in-page" if not file_part else "relative"] += 1
                destination = (path if not file_part else path.parent / file_part).resolve()
                where = "relative"
            if not destination.exists():
                problems.append(f"{name}: [{where}] the file `{file_part}` does not exist")
            elif anchor and destination in anchors and anchor not in anchors[destination]:
                problems.append(f"{name}: [{where}] `{target}` — no such heading in {destination.name}")

    problems = list(dict.fromkeys(problems))
    if problems:
        print(f"{len(problems)} problem(s):")
        print("\n".join(f"  - {p}" for p in problems))
        return 1
    print(f"OK — {len(readmes)} READMEs, links checked: {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

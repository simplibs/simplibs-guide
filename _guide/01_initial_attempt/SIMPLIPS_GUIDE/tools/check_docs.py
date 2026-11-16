"""Check the documentation of a simplibs library against its code.

Usage (from the repository root):

    python check_docs.py --package src/simplibs/style --prefix STYLE_

What it checks:

1. Every in-page link `](#anchor)` points to an existing heading.
2. Every link to another README (`](README_X.md#anchor)`, `](../README.md#anchor)`)
   points to an existing file and an existing heading.
3. Every error name in the docs (`PREFIX_SOMETHING`) exists in the code as
   `error_name="PREFIX_SOMETHING"` — and every error name in the code is listed in
   the main README.
4. Every name in the package's `__all__` is mentioned somewhere in the documentation
   (the main README may abbreviate a long family — `BRIGHT_BLACK … BRIGHT_WHITE` —
   but the helper README of that domain must list every name).

It does not run the examples — do that by hand (see README_GUIDE_DOCS.md, "Verification").
Exit code: 0 when everything is in order, 1 otherwise.
"""
from __future__ import annotations
from typing import TYPE_CHECKING
import argparse
import ast
import re
import sys
from pathlib import Path


def github_slug(heading: str) -> str:
    """The anchor GitHub makes from a heading (without the duplicate suffix)."""
    text = heading.strip().lower().replace("`", "")
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)    # emoji and punctuation go
    return text.replace(" ", "-")


def headings_of(path: Path) -> set[str]:
    """All anchors of a Markdown file; headings inside code fences are ignored."""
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
    """Targets of all Markdown links `](target)` outside code fences."""
    targets: list[str] = []
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if not in_fence:
            targets += re.findall(r"\]\(([^)\s]+)\)", line)
    return targets


def check_links(readmes: list[Path], problems: list[str]) -> None:
    anchors = {p.resolve(): headings_of(p) for p in readmes}
    for path in readmes:
        for target in links_of(path):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            destination = path if not file_part else (path.parent / file_part)
            destination = destination.resolve()
            if not destination.exists():
                problems.append(f"{path.name}: the file `{file_part}` does not exist")
                continue
            if anchor and destination in anchors and anchor not in anchors[destination]:
                problems.append(f"{path.name}: `{target}` — no such heading in {destination.name}")


def error_names_in_code(package: Path, prefix: str) -> set[str]:
    names: set[str] = set()
    for source in package.rglob("*.py"):
        names |= set(re.findall(rf'error_name\s*=\s*"({prefix}[A-Z0-9_]+)"', source.read_text(encoding="utf-8")))
    return names


def error_names_in_docs(readmes: list[Path], prefix: str) -> set[str]:
    names: set[str] = set()
    for path in readmes:
        names |= set(re.findall(rf"`({prefix}[A-Z0-9_]+)`", path.read_text(encoding="utf-8")))
    return names


def public_names(package: Path) -> list[str]:
    tree = ast.parse((package / "__init__.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "__all__" for t in node.targets):
            return [elt.value for elt in node.value.elts]            # type: ignore[attr-defined]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--package", required=True, help="the package folder, e.g. src/simplibs/style")
    parser.add_argument("--prefix", required=True, help="the error-name prefix, e.g. STYLE_")
    parser.add_argument("--root", default=".", help="the repository root (default: current folder)")
    args = parser.parse_args()

    root = Path(args.root)
    main_readme = root / "README.md"
    helper_readmes = sorted((root / "docs").glob("README_*.md"))
    readmes = [main_readme, *helper_readmes]
    problems: list[str] = []

    for path in readmes:
        if not path.exists():
            problems.append(f"{path} is missing")
    if problems:
        print("\n".join(problems))
        return 1

    # 1 + 2: links
    check_links(readmes, problems)

    # 3: error names
    in_code = error_names_in_code(Path(args.package), args.prefix)
    in_docs = error_names_in_docs(readmes, args.prefix)
    in_main = error_names_in_docs([main_readme], args.prefix)
    for name in sorted(in_docs - in_code):
        problems.append(f"error name `{name}` is in the docs but not in the code")
    for name in sorted(in_code - in_main):
        problems.append(f"error name `{name}` is in the code but not in the main README")

    # 4: public names — each must be mentioned in at least one README
    all_text = "\n".join(p.read_text(encoding="utf-8") for p in readmes)
    for name in public_names(Path(args.package)):
        if not re.search(rf"(?<![A-Z0-9_]){re.escape(name)}(?![A-Z0-9_])", all_text):
            problems.append(f"public name `{name}` (from __all__) is not mentioned in any README")

    problems = list(dict.fromkeys(problems))                         # drop repeated messages
    if problems:
        print(f"{len(problems)} problem(s):")
        print("\n".join(f"  - {p}" for p in problems))
        return 1

    print(f"OK — {len(readmes)} READMEs, {len(in_code)} error names, {len(public_names(Path(args.package)))} public names.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

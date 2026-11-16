"""Fill the anchors and the About block, then check links, contents and counts.
Run:  python build_docs.py <folder with README.md and docs/>"""
import re, sys, unicodedata
from pathlib import Path

root = Path(sys.argv[1])
about = Path(sys.argv[2]).read_text(encoding="utf-8")

def slug(heading: str) -> str:
    heading = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", heading.strip().lstrip("#").strip()).lower()
    out = []
    for ch in heading:
        cat = unicodedata.category(ch)
        if ch == "\ufe0f":
            continue
        if cat[0] in "LN" or cat[0] == "M" or ch in "_- ":
            out.append("-" if ch == " " else ch)
    return "".join(out)

def headings(text: str):
    fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,6} ", line):
            yield line

# 1. main README headings -> anchors
main = (root / "README.md").read_text(encoding="utf-8")
import json, os
keys = json.loads(os.environ.get("DOC_KEYS", "")) if os.environ.get("DOC_KEYS") else {
    "logic": "`logic/`", "actions": "`actions/`", "presets": "`presets/`", "profiles": "`profiles/`",
    "file_rules": "`file_rules/`", "constants": "`constants/`", "plugin": "`plugin/`",
}
anchors = {}
for key, marker in keys.items():
    found = [h for h in headings(main) if h.startswith("## ") and marker in h]
    assert len(found) == 1, (key, found)
    anchors[key] = slug(found[0])

# 2. substitute placeholders, paste the About block
for path in [root / "README.md", *sorted((root / "docs").rglob("*.md"))]:
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"@@A:(\w+)@@", lambda m: anchors[m.group(1)], text)
    text = text.replace("@@ABOUT@@", about.rstrip("\n"))
    text = text.replace("\r\n", "\n").rstrip("\n") + "\n"
    path.write_text(text, encoding="utf-8")

# 3. checks
problems = []
files = {p.resolve(): p.read_text(encoding="utf-8") for p in [root / "README.md", *sorted((root / "docs").rglob("*.md"))]}
slugs = {p: {slug(h) for h in headings(t)} for p, t in files.items()}

for p, t in files.items():
    body = re.sub(r"```.*?```", "", t, flags=re.S)
    for m in re.finditer(r"\]\(([^)\s]+)\)", body):
        url = m.group(1)
        if url.startswith(("http://", "https://")):
            if "/blob/main/" in url and "github.com/simplibs/simplibs-extractor-" in url:
                rel = url.split("blob/main/")[1].split("#")[0]
                if rel != "LICENSE" and not (root / rel).exists():
                    problems.append(f"{p.name}: dead GitHub link {url}")
            continue
        target, _, frag = url.partition("#")
        tp = (p.parent / target).resolve() if target else p
        if not tp.exists():
            problems.append(f"{p.name}: missing file {url}")
        elif frag and frag not in slugs.get(tp, set()):
            problems.append(f"{p.name}: missing anchor {url}")

    # contents vs cards (helper READMEs only)
    if p.name != "README.md":
        cards = [h for h in headings(t) if h.startswith("### ")]
        toc = re.search(r"## 🧭 Table of Contents\n(.*?)\n---", t, re.S)
        toc_links = set(re.findall(r"\]\(#([^)]+)\)", toc.group(1))) if toc else set()
        for h in cards:
            if slug(h) not in toc_links:
                problems.append(f"{p.name}: card not in the contents: {h}")
        for l in toc_links:
            if l not in slugs[p]:
                problems.append(f"{p.name}: contents link without a heading: #{l}")
        # every card ends with a back-to-top
        parts = re.split(r"\n### ", t)
        for part in parts[1:]:
            if "[▲ Back to top](#-table-of-contents)" not in part:
                problems.append(f"{p.name}: card without Back to top: {part.splitlines()[0]}")
        if t.count("[⬅️ Back to main README]") != 2:
            problems.append(f"{p.name}: the link back must be twice")

# 4. About block is the template
main = (root / "README.md").read_text(encoding="utf-8")
if not main.endswith(about.rstrip("\n") + "\n"):
    problems.append("README.md: the About block differs from the template")

# 5. prose width of main/prose is not checked; line endings
for p, t in files.items():
    if "\r" in t:
        problems.append(f"{p.name}: CR found")

print("\n".join(problems) if problems else "OK: links, anchors, contents, About block")

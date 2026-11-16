"""Apply two decisions to the helper-README guide (run it in the folder `readmes/helper_readmes/`, or pass the folder as an argument).

  1. The simplified card and the constant card are told apart by NATURE: a callable gets `Main input / Returns`,
     a value that is not called gets `Type:`.
  2. A README of an extension point (how to write your own mode, rule or plugin) is, for now, a README with cards
     that opens with a "how to write your own" chapter; a named variant waits for a second example.

Every replacement must match exactly once, otherwise nothing is written (the script stops and says which one failed).
Usage:  python patch_helper_guide.py [folder]
"""
import sys
from pathlib import Path

folder = Path(sys.argv[1] if len(sys.argv) > 1 else ".")

PATCHES = {
    "README_GUIDE_HELPER_READMES.md": [
        # status line
        ("🟡 Provisional: the extension-point README ([open questions](#open-questions)) and the exact wording of the lighter cards.",
         "🟡 Provisional: a named variant for extension-point READMEs ([open questions](#open-questions)) and the exact wording of the lighter cards."),
        # variants table: Simplified / Constant told apart by nature
        ("| **Simplified** | a preset or a constant that takes no arguments | description, `Main input` / `Returns` (or `Type`), an example; no Parameters |",
         "| **Simplified** | a callable that takes no parameters (a preset, a ready-made chain, an alias) | description, `Main input` / `Returns`, an example; no Parameters |"),
        ("| **Constant** | a fixed value | `**Type:**` instead of Parameters; the value; where it is used |",
         "| **Constant** | a value that is not called (a constant, a code, a prefix) | `**Type:**` instead of Parameters; the value; where it is used. An object that is both called and carries attributes may show both lines |"),
        # new subsection about extension points, placed before "Section by section"
        ("### Section by section\n",
         "### When the folder is an extension point\n\n"
         "A folder the reader builds on — a base class to subclass, a rule or a plugin to write — may open with a short chapter *How to write your own …*:\n"
         "what to override and what never, what the framework hands in, and then the cards of the tools it offers. It may end with one or two complete worked\n"
         "examples (the built-in implementations shown as code). This is still a README with cards; a **named variant** waits until a second example shows\n"
         "what repeats.\n\n"
         "### Section by section\n"),
        # open question becomes a decided note
        ("* **An extension-point README** (how to write your own mode, rule or plugin — `README_CUSTOM_MODES` is one): a tutorial followed by reference cards. It may be a\n"
         "  variant of the single-element README or of the one with cards; only its headings were seen when this guide was written.",
         "* **A named variant for extension-point READMEs** (how to write your own mode, rule or plugin — `README_CUSTOM_MODES` is one). For now they are written as a README\n"
         "  with cards that opens with a *how to write your own* chapter ([above](#when-the-folder-is-an-extension-point)); a formal variant waits for a second example."),
    ],
    "CARD_VARIANTS.template.md": [
        ("| 5 | [Simplified](#5-simplified) | a preset, an alias, a recipe without arguments |",
         "| 5 | [Simplified](#5-simplified) | a callable without parameters: a preset, an alias, a ready-made chain |"),
        ("| 6 | [Constant](#6-constant) | a fixed value |",
         "| 6 | [Constant](#6-constant) | a value that is not called |"),
        ("For an element that takes no arguments: no *Parameters*.",
         "For a callable that takes no parameters (a preset, a chain, an alias): no *Parameters*. A value that is not called is variant 6."),
    ],
}

# 1. check everything first, write only if every replacement matches exactly once
loaded = {}
for name, patches in PATCHES.items():
    path = folder / name
    if not path.exists():
        sys.exit(f"missing file: {path}")
    text = path.read_text(encoding="utf-8")
    for old, _ in patches:
        count = text.count(old)
        if count != 1:
            sys.exit(f"{name}: expected 1 match, found {count} for:\n  {old[:90]}…")
    loaded[name] = text

# 2. apply and write
for name, patches in PATCHES.items():
    text = loaded[name]
    for old, new in patches:
        text = text.replace(old, new)
    (folder / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"patched {name}: {len(patches)} change(s)")

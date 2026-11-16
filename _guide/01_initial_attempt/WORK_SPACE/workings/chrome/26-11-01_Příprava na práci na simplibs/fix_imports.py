"""Oprava importů po rozdělení code-extractoru.

Spuštění: dej tento soubor do kořene knihovny (vedle složky `src`) a spusť ho.
Funguje v knihovně `extractor_python` i v `extractor_javascript`.

Co dělá:
1. U každého souboru zjistí, kde ležel PŘED přesunem.
2. Každý relativní import přepočítá na novou polohu.
3. `Span` přepne na `from simplibs.text import Span`.
4. `AnyParentNameIs` přepne na `from simplibs.path.rules import AnyParentNameIs`.
5. `by_suffix` přepne na `from simplibs.extractor import by_suffix`.
6. Na konci vypíše importy, které míří na neexistující soubor.

Soubory `__init__.py` nechává být (ty přepisuje Claude).
Skript jde spustit jen jednou: po běhu vytvoří soubor `.fix_imports.done`.
"""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src" / "simplibs"
DONE_FILE = ROOT / ".fix_imports.done"

# Knihovna -> jazyk, podle něhož ležely složky `logic/<jazyk>` a `actions/<jazyk>`
LIBRARIES = {
    "extractor_python": "python",
    "extractor_javascript": "javascript",
}

# Přesná jména, která se nepřepočítávají, ale přepínají na jinou knihovnu
NAME_TO_LIBRARY = {
    "Span": "simplibs.text",
    "AnyParentNameIs": "simplibs.path.rules",
    "by_suffix": "simplibs.extractor",
}

HEADER = re.compile(r"^(?P<indent>\s*)from (?P<dots>\.+)(?P<module>[\w\.]*) import (?P<names>.*)$")


# ----------------------------------------------------------------------
# Kde soubor ležel dřív a kam míří starý import dnes
# ----------------------------------------------------------------------
def old_location(parts: tuple[str, ...], language: str) -> tuple[str, ...]:
    """Poloha souboru před přesunem (části cesty bez `.py`)."""

    # 1. `logic/x` a `actions/x` ležely v podsložce jazyka
    if parts[0] in ("logic", "actions") and len(parts) > 1:
        return (parts[0], language) + parts[1:]

    # 2. Pythonové profily ležely v `profiles/python`
    if parts[0] == "profiles" and language == "python" and len(parts) > 1:
        return ("profiles", "python") + parts[1:]

    return parts


def new_target(parts: tuple[str, ...], language: str) -> tuple[str, ...]:
    """Kde dnes leží to, na co mířil starý import (části cesty bez `.py`)."""

    # 1. `logic.<jazyk>.x` je dnes `logic.x`
    if len(parts) >= 2 and parts[0] in ("logic", "actions") and parts[1] == language:
        return (parts[0],) + parts[2:]

    # 2. `profiles.python.x` je dnes `profiles.x`
    if len(parts) >= 2 and parts[0] == "profiles" and parts[1] == "python" and language == "python":
        return ("profiles",) + parts[2:]

    return parts


def relative_module(current_dir: tuple[str, ...], target: tuple[str, ...]) -> str:
    """Zapíše cíl jako relativní import z dané složky (např. `...annotations`)."""

    # 1. Kolik složek mají cesty společných
    common = 0
    for a, b in zip(current_dir, target):
        if a != b:
            break
        common += 1

    # 2. Kolik úrovní nahoru a co z cíle zbývá
    up = len(current_dir) - common
    rest = ".".join(target[common:])
    return "." * (up + 1) + rest


# ----------------------------------------------------------------------
# Přepis jednoho souboru
# ----------------------------------------------------------------------
def fix_file(path: Path, package: Path, language: str) -> tuple[str, bool]:
    """Vrátí nový text souboru a informaci, zda se změnil."""

    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")

    new_parts = path.relative_to(package).with_suffix("").parts
    old_parts = old_location(new_parts, language)
    old_dir = old_parts[:-1]
    new_dir = new_parts[:-1]

    extra_imports: list[str] = []
    result: list[str] = []

    for line in lines:
        match = HEADER.match(line)
        if not match:
            result.append(line)
            continue

        # 1. Kam mířil starý import (v původním stromu)
        dots = len(match["dots"])
        module = tuple(p for p in match["module"].split(".") if p)
        base = old_dir[: len(old_dir) - (dots - 1)] if dots > 1 else old_dir
        old_target = base + module

        names_text = match["names"]

        # 2. Jména, která se stěhují do jiné knihovny
        names = [n.strip() for n in names_text.strip("() ").split(",") if n.strip()]
        moved = [n for n in names if n in NAME_TO_LIBRARY and _is_moved_name(n, old_target)]
        if moved:
            if "(" in names_text and ")" not in names_text:
                raise ValueError(f"{path}: víceřádkový import s '{moved[0]}', oprav ručně.")
            for name in moved:
                extra_imports.append(f"from {NAME_TO_LIBRARY[name]} import {name}")
            kept = [n for n in names if n not in moved]
            if not kept:
                continue  # celý řádek zmizel
            names_text = ", ".join(kept)

        # 3. Ostatní: přepočítat polohu
        target = new_target(old_target, language)
        new_module = relative_module(new_dir, target)
        result.append(f"{match['indent']}from {new_module} import {names_text}")

    # 4. Nové absolutní importy do horní skupiny
    if extra_imports:
        result = _insert_top_imports(result, sorted(set(extra_imports)))

    # 5. Osiřelé komentáře `# Outers` / `# Inners` pryč
    result = _drop_orphan_comments(result)

    new_text = "\n".join(result)
    return new_text, new_text != text


def _is_moved_name(name: str, old_target: tuple[str, ...]) -> bool:
    """Je to opravdu ten `Span`/`AnyParentNameIs`/`by_suffix` z naší knihovny?"""

    if name == "Span":
        return old_target == ("annotations",)
    if name == "AnyParentNameIs":
        return old_target == ("file_rules", "AnyParentNameIs")
    if name == "by_suffix":
        return old_target[:2] == ("profiles", "_helpers")
    return False


def _insert_top_imports(lines: list[str], new_lines: list[str]) -> list[str]:
    """Vloží absolutní importy do horní skupiny: sloučí je se stejným modulem, jinak podle abecedy."""

    # 1. Horní skupina končí prvním komentářem `# Outers`/`# Inners` nebo relativním importem
    end = len(lines)
    for index, line in enumerate(lines):
        if line.startswith("# Outers") or line.startswith("# Inners") or line.startswith("from ."):
            end = index
            break

    for new_line in new_lines:
        module, name = _split_import(new_line)

        # 2. Stejný modul už v horní skupině je: připsat jméno na jeho řádek
        merged = False
        for index in range(end):
            existing = _split_import(lines[index])
            if existing and existing[0] == module and "(" not in lines[index]:
                names = sorted(set(n.strip() for n in existing[1].split(",")) | {name})
                lines[index] = f"from {module} import {', '.join(names)}"
                merged = True
                break
        if merged:
            continue

        # 3. Jinak před první `from simplibs...`, který je v abecedě až za ním
        at = None
        last = -1
        for index in range(end):
            if lines[index].startswith(("from ", "import ")):
                last = index
            existing = _split_import(lines[index])
            if at is None and existing and existing[0].startswith("simplibs") and existing[0] > module:
                at = index
        if at is None:
            at = last + 1
        lines.insert(at, new_line)
        end += 1

    return lines


def _split_import(line: str) -> tuple[str, str] | None:
    """`from a.b import c, d` -> (`a.b`, `c, d`); jiný řádek -> None."""

    match = re.match(r"^from ([\w\.]+) import (.+)$", line)
    if not match or match.group(1).startswith("."):
        return None
    return match.group(1), match.group(2)


def _drop_orphan_comments(lines: list[str]) -> list[str]:
    """Smaže `# Outers`/`# Inners`, za kterými už žádný import nenásleduje."""

    cleaned: list[str] = []
    for index, line in enumerate(lines):
        if line.strip() in ("# Outers", "# Inners"):
            following = lines[index + 1] if index + 1 < len(lines) else ""
            if not following.startswith(("from ", "import ")):
                continue
        cleaned.append(line)
    return cleaned


# ----------------------------------------------------------------------
# Kontrola: míří každý relativní import na existující soubor?
# ----------------------------------------------------------------------
def find_broken(package: Path) -> list[str]:
    """Relativní importy, jejichž cílový soubor ani složka neexistuje."""

    broken: list[str] = []
    for path in sorted(package.rglob("*.py")):
        if path.name == "__init__.py":
            continue
        current = path.relative_to(package).parent.parts
        for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), start=1):
            match = HEADER.match(line)
            if not match:
                continue
            dots = len(match["dots"])
            module = [p for p in match["module"].split(".") if p]
            base = current[: len(current) - (dots - 1)] if dots > 1 else current
            target = package.joinpath(*base, *module)
            if not (target.with_suffix(".py").exists() or (target / "__init__.py").exists()):
                shown = path.relative_to(package).as_posix()
                broken.append(f"{shown}  (řádek {number}):  {line.strip()}")
    return broken


# ----------------------------------------------------------------------
# Hlavní běh
# ----------------------------------------------------------------------
def main() -> None:

    # 1. Jen jednou
    if DONE_FILE.exists():
        raise SystemExit("Skript už jednou běžel (existuje .fix_imports.done). Smaž ho, jen pokud víš, proč.")

    # 2. Najít knihovnu
    found = [(SRC / name, language) for name, language in LIBRARIES.items() if (SRC / name).is_dir()]
    if not found:
        raise SystemExit(f"Nenašel jsem {SRC}/extractor_python ani extractor_javascript.")

    # 3. Opravit soubory
    changed = 0
    for package, language in found:
        print(f"\nKnihovna: {package.name}")
        for path in sorted(package.rglob("*.py")):
            if path.name == "__init__.py":
                continue
            new_text, is_changed = fix_file(path, package, language)
            if is_changed:
                path.write_text(new_text, encoding="utf-8", newline="\n")
                changed += 1
                print(f"  Opraveno: {path.relative_to(package).as_posix()}")

    DONE_FILE.write_text("done\n", encoding="utf-8")
    print(f"\nHotovo: {changed} souborů změněno.")

    # 4. Kontrola
    for package, _ in found:
        broken = find_broken(package)
        print(f"\nKontrola {package.name}: {len(broken)} importů míří na neexistující soubor.")
        for item in broken:
            print(f"  ! {item}")
    print("\nTo, co je v kontrole, buď přepíše Claude, nebo je to smazané.")


if __name__ == "__main__":
    main()

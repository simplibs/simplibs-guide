"""Oprava starších testů, které čekají jen dva výstupní formáty (`markdown`, `plain`).

Spuštění: dej tento soubor do kořene knihovny (vedle složky `tests`) a spusť ho.

Co dělá:
1. V souborech ve složce `tests/` nahradí přesné seznamy formátů o nový formát `batch`:
   ["markdown", "plain"]            -> ["batch", "markdown", "plain"]
   {"markdown", "plain"}            -> {"batch", "markdown", "plain"}
   ("markdown", "plain")            -> ("batch", "markdown", "plain")
   ["custom", "markdown", "plain"]  -> ["batch", "custom", "markdown", "plain"]
2. Vypíše ostatní řádky, kde se píše "plain", abys viděl, co zůstalo (informativně, nic se tam nemění).

Soubory mění jen ty, kde se nějaký přesný seznam najde. Jde pustit znovu: už upravené nepozná jako nutné.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
TESTS = ROOT / "tests"

REPLACEMENTS = [
    ('["custom", "markdown", "plain"]', '["batch", "custom", "markdown", "plain"]'),
    ('["markdown", "plain"]', '["batch", "markdown", "plain"]'),
    ('{"markdown", "plain"}', '{"batch", "markdown", "plain"}'),
    ('("markdown", "plain")', '("batch", "markdown", "plain")'),
]

# Soubory, které patří k nové funkci a nesmí se upravovat
SKIP = {"test_render_batch.py", "test_batch_output.py", "test_fix_renderer_format_tests.py"}


def main() -> None:
    if not TESTS.is_dir():
        raise SystemExit(f"Nenašel jsem složku {TESTS}")

    changed = 0
    leftovers: list[str] = []

    for path in sorted(TESTS.rglob("*.py")):
        if path.name in SKIP:
            continue

        raw = path.read_bytes().decode("utf-8")
        crlf = "\r\n" in raw
        text = raw.replace("\r\n", "\n")
        new = text

        # 1. Přesné seznamy (nejdelší vzor první, ať se nenahradí jeho část)
        counts = []
        for old, replacement in REPLACEMENTS:
            if old in new:
                hits = new.count(old)
                new = new.replace(old, replacement)
                counts.append(hits)

        if new != text:
            path.write_bytes((new.replace("\n", "\r\n") if crlf else new).encode("utf-8"))
            changed += 1
            print(f"  + {path.relative_to(ROOT).as_posix()}: upraveno ({sum(counts)}×)")

        # 2. Ostatní místa, kde se píše "plain" (informativně)
        for number, line in enumerate(new.split("\n"), start=1):
            if '"plain"' in line and '"batch"' not in line:
                leftovers.append(f"{path.relative_to(ROOT).as_posix()}:{number}: {line.strip()[:110]}")

    print(f"\nHotovo: {changed} souborů upraveno.")
    if leftovers:
        print("\nOstatní řádky s \"plain\" (nic se tam nezměnilo; zkontroluj, jestli čekají dva formáty):")
        for item in leftovers[:40]:
            print("  ", item)
        if len(leftovers) > 40:
            print(f"   ... a dalších {len(leftovers) - 40}")


if __name__ == "__main__":
    main()

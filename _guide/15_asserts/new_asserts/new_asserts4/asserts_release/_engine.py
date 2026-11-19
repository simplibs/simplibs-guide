"""Společný engine pro apply.py skripty jednotlivých knihoven.

Nic z toho není potřeba spouštět přímo. Každá knihovna má vlastní `apply.py`, který tento modul importuje.

Zásady
    * Soubor se zapisuje s tím koncem řádku, který knihovna už používá (zjišťuje se z pyproject.toml):
      exception, rules, validate a spol. mají CRLF, serialize má LF.
    * Úpravy textu jsou "kotvené": hledaný text musí být v souboru přesně jednou. Jinak se nic nezapíše
      a skript to nahlásí (nic se nepřepíše naslepo).
    * Skript je idempotentní: co už je aplikované, přeskočí.
    * `--dry-run` nic nezapíše, jen vypíše, co by udělal.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


class Engine:
    def __init__(self, lib_name: str, package_dir: Path) -> None:
        ap = argparse.ArgumentParser(description=f"Aplikuje balíček pro {lib_name}.")
        ap.add_argument("repo", type=Path, help=f"kořen repozitáře knihovny ({lib_name}), tedy složka s pyproject.toml")
        ap.add_argument("--dry-run", action="store_true", help="nic nezapisovat, jen vypsat")
        args = ap.parse_args()

        self.lib = lib_name
        self.root: Path = args.repo.resolve()
        self.dry: bool = args.dry_run
        self.files_dir = package_dir / "files"
        self.problems: list[str] = []
        self.done = 0
        self.skipped = 0

        if not (self.root / "pyproject.toml").exists():
            sys.exit(f"V '{self.root}' není pyproject.toml. Zadejte kořen repozitáře {lib_name}.")
        raw = (self.root / "pyproject.toml").read_bytes()
        self.eol = "\r\n" if b"\r\n" in raw else "\n"
        print(f"== {lib_name} -> {self.root}  (konce řádků: {'CRLF' if self.eol == chr(13)+chr(10) else 'LF'}"
              f"{', DRY-RUN' if self.dry else ''})")

    # ---------- pomocné ----------
    def _read(self, path: Path) -> str:
        return path.read_bytes().decode("utf-8").replace("\r\n", "\n")

    def _write(self, path: Path, text: str) -> None:
        if self.dry:
            return
        eol = self.eol
        if path.exists():  # an existing file keeps its own line endings
            eol = "\r\n" if b"\r\n" in path.read_bytes() else "\n"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.replace("\n", eol).encode("utf-8"))

    # ---------- operace ----------
    def copy_files(self) -> None:
        """Zkopíruje celý strom `files/` do repozitáře (nové soubory vytvoří, existující přepíše)."""
        if not self.files_dir.exists():
            return
        for src in sorted(p for p in self.files_dir.rglob("*")
                          if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"):
            rel = src.relative_to(self.files_dir)
            dst = self.root / rel
            new_text = src.read_bytes().decode("utf-8").replace("\r\n", "\n")
            if dst.exists():
                if self._read(dst) == new_text:
                    print(f"  = beze změny   {rel.as_posix()}")
                    self.skipped += 1
                    continue
                verb = "přepsán"
            else:
                verb = "nový"
            print(f"  + {verb:<12} {rel.as_posix()}")
            self._write(dst, new_text)
            self.done += 1

    def edit(self, rel: str, old: str, new: str, *, label: str) -> None:
        """Nahradí `old` textem `new`. `old` musí být v souboru právě jednou."""
        path = self.root / rel
        if not path.exists():
            self.problems.append(f"{rel}: soubor neexistuje ({label})")
            return
        text = self._read(path)
        if new in text:
            print(f"  = už aplikováno {rel}  [{label}]")
            self.skipped += 1
            return
        count = text.count(old)
        if count != 1:
            self.problems.append(f"{rel}: kotva pro '{label}' nalezena {count}x (očekáváno 1x). Nic nezapsáno.")
            return
        print(f"  ~ upraven      {rel}  [{label}]")
        self._write(path, text.replace(old, new))
        self.done += 1

    def bump_version(self, old: str, new: str) -> None:
        path = self.root / "pyproject.toml"
        text = self._read(path)
        if f'version = "{new}"' in text:
            print(f"  = verze už je {new}")
            self.skipped += 1
            return
        marker = f'version = "{old}"'
        if text.count(marker) != 1:
            self.problems.append(f"pyproject.toml: očekávána verze {old}, nalezeno {text.count(marker)}x")
            return
        print(f"  ~ verze        pyproject.toml  {old} -> {new}")
        self._write(path, text.replace(marker, f'version = "{new}"'))
        self.done += 1

    def changelog(self, version: str, entry: str) -> None:
        """Vloží položku `## [version]` nad nejnovější existující verzi."""
        path = self.root / "CHANGELOG.md"
        text = self._read(path)
        if f"## [{version}]" in text:
            print(f"  = CHANGELOG už obsahuje {version}")
            self.skipped += 1
            return
        m = re.search(r"^## \[", text, flags=re.M)
        if not m:
            self.problems.append("CHANGELOG.md: nenalezen žádný záhlaví '## ['")
            return
        print(f"  ~ CHANGELOG    přidána verze {version}")
        self._write(path, text[: m.start()] + entry.strip("\n") + "\n\n---\n\n" + text[m.start():])
        self.done += 1

    def finish(self) -> None:
        print(f"-- hotovo: změněno {self.done}, přeskočeno {self.skipped}, problémů {len(self.problems)}")
        for p in self.problems:
            print(f"   ! {p}")
        if self.problems:
            sys.exit(1)

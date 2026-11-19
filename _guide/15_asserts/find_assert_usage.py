"""Najde v celém stromu simplibs volání assertů, která mohou zasáhnout nové kontroly z new_asserts.

Použití (spusťte z libovolného místa, stačí cesta ke kořeni):

    python find_assert_usage.py G:/!!!PYTHON/simplibs/LIBS
    python find_assert_usage.py G:/!!!PYTHON/simplibs/LIBS --out assert_usage_report.md

Jen čte, nic nemění. Výsledek je Markdown (do konzole, a s --out i do souboru).
Stačí standardní knihovna Pythonu 3.11+.

Co hledá
    RISK  volání, které nové chování POTVRZENĚ rozbije (literální hodnoty v kódu)
    CHECK volání, o kterém ze zdroje nejde rozhodnout (např. `**kwargs`), nebo kde jde o změnu,
          kterou je třeba ověřit během běhu testů
    INFO  všechna volání nástroje, jehož chování se změnilo jen v názvech nebo zpřísnění
    PIN   texty (názvy subtestů), na které se testy mohou spoléhat, a které se změnily
"""

from __future__ import annotations

import argparse
import ast
import sys
from dataclasses import dataclass
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "venv", "env", "__pycache__", "node_modules", "site-packages",
             "build", "dist", ".pytest_cache", ".mypy_cache", ".idea", ".tox"}

# Texty, které se změnily a které by test mohl porovnávat doslova.
PINNED_STRINGS = {
    "serialize returns valid JSON-compatible data": "assert_round_trip (názvy subtestů dostaly prefix [anotace])",
    "serialize returns the same data every time": "assert_round_trip (názvy subtestů dostaly prefix [anotace])",
    "deserialize(serialize(value)) equals the value": "assert_round_trip (názvy subtestů dostaly prefix [anotace])",
    "from_json(to_json(value)) equals the value": "assert_round_trip (názvy subtestů dostaly prefix [anotace])",
    "Identity Check:": "assert_action_alias (nové názvy: [alias] test_alias_is_canonical)",
    "Smoke Test Execution:": "assert_action_alias (nové názvy: [alias] test_smoke_run)",
}


@dataclass
class Finding:
    level: str  # RISK | CHECK | INFO | PIN
    tool: str
    path: Path
    line: int
    note: str


def _call_name(node: ast.Call) -> str | None:
    f = node.func
    if isinstance(f, ast.Name):
        return f.id
    if isinstance(f, ast.Attribute):
        return f.attr
    return None


def _kw(node: ast.Call) -> dict[str, ast.expr]:
    return {k.arg: k.value for k in node.keywords if k.arg is not None}


def _has_spread(node: ast.Call) -> bool:
    return any(k.arg is None for k in node.keywords) or any(isinstance(a, ast.Starred) for a in node.args)


def _is_false(expr: ast.expr | None) -> bool:
    return isinstance(expr, ast.Constant) and expr.value is False


def _is_unset_or_missing(expr: ast.expr | None) -> bool:
    return expr is None or (isinstance(expr, ast.Name) and expr.id == "UNSET") \
        or (isinstance(expr, ast.Attribute) and expr.attr == "UNSET")


def _truthy_given(expr: ast.expr | None) -> bool:
    """True, pokud je argument zadán a zdroj ukazuje, že není prázdný/None."""
    if expr is None:
        return False
    if isinstance(expr, ast.Constant) and expr.value in (None, False, "", 0):
        return False
    if isinstance(expr, (ast.List, ast.Tuple)) and not expr.elts:
        return False
    return True


def analyse_call(node: ast.Call, name: str, path: Path) -> list[Finding]:
    kw = _kw(node)
    spread = _has_spread(node)
    out: list[Finding] = []
    line = node.lineno

    def add(level: str, note: str) -> None:
        out.append(Finding(level, name, path, line, note))

    if name == "assert_action":
        init = kw.get("invalid_init_params")
        has_init = _truthy_given(init)
        deep_false = _is_false(kw.get("deep_check"))
        problems = []
        if has_init and "action_class" not in kw and not spread:
            problems.append("invalid_init_params bez action_class")
        if deep_false:
            for p in ("expected_input_type", "expected_output_type"):
                if p in kw and not _is_unset_or_missing(kw[p]):
                    problems.append(f"{p} spolu s deep_check=False")
            if has_init:
                problems.append("invalid_init_params spolu s deep_check=False")
        if "expected_outputs" in kw and "valid_values" not in kw and not spread:
            problems.append("expected_outputs bez valid_values")
        if problems:
            add("RISK", "nově ValueError: " + "; ".join(problems))
        elif spread:
            add("CHECK", "volání s **kwargs, nelze ze zdroje posoudit")
        else:
            add("INFO", "volání assert_action (bez rizikové kombinace)")

    elif name == "assert_rule_contract":
        if _truthy_given(kw.get("invalid_init_params")) and _is_false(kw.get("deep_check")):
            add("RISK", "invalid_init_params spolu s deep_check=False -> nově AssertionError")
        elif spread and ("invalid_init_params" in kw or "deep_check" in kw):
            add("CHECK", "volání s **kwargs, nelze ze zdroje posoudit")

    elif name == "assert_action_alias":
        has_a = "sample_action" in kw
        has_b = "expected_output" in kw
        if has_a != has_b and not spread:
            add("RISK", "jen jeden z páru sample_action/expected_output -> nově ValueError")
        else:
            add("INFO", "volání assert_action_alias (změnily se názvy subtestů)")

    elif name == "assert_validate_wrapper":
        extra = []
        if "expected_exception_type" not in kw:
            extra.append("očekává se ValidationError (výchozí)")
        add("CHECK", "nové: signature_no_extra_params a typ výjimky; " + ", ".join(extra))

    elif name == "assert_round_trip":
        add("INFO", "volání assert_round_trip (názvy subtestů mají nově prefix [anotace])")

    elif name == "assert_immutable_behavior":
        add("CHECK", "nově musí být new_value platná a odlišná od aktuální hodnoty")

    elif name in ("assert_simple_object", "ObjectCase"):
        if "test_immutability" in kw:
            add("CHECK", "test_immutability: hodnota musí být platná a odlišná od aktuální (a nesmí to být InnerValue)")

    elif name == "assert_type_contract":
        pass  # nový parametr je volitelný, nic se nerozbije

    return out


def scan_file(path: Path) -> list[Finding]:
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return []
    findings: list[Finding] = []

    for needle, why in PINNED_STRINGS.items():
        if needle in text:
            for i, ln in enumerate(text.splitlines(), 1):
                if needle in ln:
                    findings.append(Finding("PIN", why.split(" ")[0], path, i, f"text „{needle}“ — {why}"))

    try:
        tree = ast.parse(text)
    except SyntaxError:
        return findings
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            n = _call_name(node)
            if n:
                findings.extend(analyse_call(node, n, path))
    return findings


def is_definition_file(path: Path) -> bool:
    """Soubory, ve kterých nástroj jen žije (src/.../testing/...), nejsou volání."""
    p = path.as_posix()
    return "/src/" in p and "/testing/" in p


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", type=Path, help="kořen stromu (např. složka LIBS)")
    ap.add_argument("--out", type=Path, default=None, help="uložit report do souboru")
    ap.add_argument("--no-info", action="store_true", help="vynechat řádky INFO")
    args = ap.parse_args()

    if not args.root.exists():
        print(f"Cesta neexistuje: {args.root}", file=sys.stderr)
        return 2

    findings: list[Finding] = []
    files = 0
    for path in args.root.rglob("*.py"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files += 1
        for f in scan_file(path):
            # volání uvnitř definic nástrojů (orchestrátory volají čepele) nehlásíme jako uživatele
            if is_definition_file(f.path):
                continue
            findings.append(f)

    order = {"RISK": 0, "CHECK": 1, "PIN": 2, "INFO": 3}
    findings.sort(key=lambda f: (order[f.level], f.tool, str(f.path), f.line))
    if args.no_info:
        findings = [f for f in findings if f.level != "INFO"]

    lines: list[str] = []
    lines.append("# Report: volání assertů zasažených změnami z new_asserts\n")
    lines.append(f"Prohledáno souborů `.py`: {files}\n")
    counts = {lvl: sum(1 for f in findings if f.level == lvl) for lvl in order}
    lines.append("| Úroveň | Počet |\n|---|---|")
    for lvl in order:
        lines.append(f"| {lvl} | {counts[lvl]} |")
    lines.append("")

    for lvl, title in (("RISK", "RISK — nové chování tato volání potvrzeně rozbije"),
                       ("CHECK", "CHECK — ověřit při běhu testů"),
                       ("PIN", "PIN — testy závislé na změněných textech"),
                       ("INFO", "INFO — všechna ostatní volání zasažených nástrojů")):
        group = [f for f in findings if f.level == lvl]
        if not group:
            continue
        lines.append(f"## {title}\n")
        lines.append("| Nástroj | Soubor:řádek | Poznámka |\n|---|---|---|")
        for f in group:
            try:
                rel = f.path.relative_to(args.root).as_posix()
            except ValueError:
                rel = f.path.as_posix()
            lines.append(f"| `{f.tool}` | `{rel}:{f.line}` | {f.note} |")
        lines.append("")

    report = "\n".join(lines)
    print(report)
    if args.out:
        args.out.write_text(report, encoding="utf-8")
        print(f"\n(Report uložen do {args.out})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

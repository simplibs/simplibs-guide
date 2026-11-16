"""Tiny follow-up patch: fills the empty step comment in decorators/signature.py.

    python patch_signature_followup.py [--root PATH]
"""
import argparse
from pathlib import Path

OLD = "        # 2.\n        param_sources = params\n"
NEW = "        # 2. The function is one of the sources: before `params` or behind them\n        param_sources = params\n"

parser = argparse.ArgumentParser()
parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent / "src" / "simplibs" / "signature")
path = parser.parse_args().root / "decorators" / "signature.py"
text = path.read_text(encoding="utf-8")

if OLD in text:
    path.write_text(text.replace(OLD, NEW), encoding="utf-8", newline="\n")
    print("fixed:", path)
elif NEW in text:
    print("already fixed:", path)
else:
    raise SystemExit(f"expected comment not found in {path}")

"""F-D2-23 recheck (T-AUD-666, 2026-12-13): compares the ontology catch-all set with today's GASLab docs.

Run: C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D2/F-D2-23.py (read-only; prints one RESULT line)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "labs/gaslab"))
sys.stdout.reconfigure(encoding="utf-8")  # pyright: ignore[reportAttributeAccessIssue]

import yaml  # noqa: E402


def grep(rel: str, pattern: str) -> list[str]:
    lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
    return [f"{rel}:{i}: {ln.strip()[:160]}" for i, ln in enumerate(lines, 1) if re.search(pattern, ln)]


def walk(node, out: list[str]) -> None:
    """Collect every mapping key whose value carries signature_type: catch_all."""
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, dict) and v.get("signature_type") == "catch_all":
                out.append(str(k))
            walk(v, out)
    elif isinstance(node, list):
        for v in node:
            walk(v, out)


ca: list[str] = []
walk(yaml.safe_load((ROOT / "labs/gaslab/gaslab/data/gas_lab_ontology.yaml").read_text(encoding="utf-8")), ca)
print("ontology catch_all:", sorted(ca))
docs = (grep("labs/gaslab/docs/HLD_GASLab.md", r"catch-all entries|^\| Catch-all|Catalyst \(DNA-gated\)|INCOMPLETE_OXIDATION\)")
        + grep("labs/gaslab/docs/PRD_GASLab.md", r"catch-all")
        + grep("labs/gaslab/docs/ADR_GASLab.md", r"catch-all faults"))
print("\n".join(docs))
gated_io = any("Catalyst (DNA-gated)" in d and "INCOMPLETE_OXIDATION" in d for d in docs)
three = any(re.search(r"\b3 catch-all", d) for d in docs)
print("RESULT:", "defect gone: 4 catch-alls in ontology and docs; INCOMPLETE_OXIDATION not filed as DNA-gated"
      if len(ca) == 4 and not gated_io and not three else "defect reproduces")

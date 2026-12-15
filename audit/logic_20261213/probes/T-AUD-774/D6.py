"""Probe D6: EGR_STUCK_CLOSED is mapped to a family but _match_gas_profile can never return it (d_nox unused)."""

from __future__ import annotations

import ast
import inspect
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
p = str(ROOT / "labs/comlab")
if p not in sys.path:
    sys.path.insert(0, p)

from comlab.analytics.delta_engine import DeltaEngine  # noqa: E402


def main() -> int:
    src = textwrap.dedent(inspect.getsource(DeltaEngine._match_gas_profile))
    fn = ast.parse(src).body[0]
    returned = {
        n.value.value
        for n in ast.walk(fn)
        if isinstance(n, ast.Return) and isinstance(n.value, ast.Constant)
    }
    names = {n.id for n in ast.walk(fn) if isinstance(n, ast.Name)}
    mapped = "EGR_STUCK_CLOSED" in DeltaEngine._GAS_FAMILY
    if mapped and "EGR_STUCK_CLOSED" not in returned and "d_nox" not in names:
        print(
            f"REPRO D6 _GAS_FAMILY maps EGR_STUCK_CLOSED but _match_gas_profile returns {sorted(returned)} "
            "and never reads d_nox vs no dead mapping (T-AUD-513 retired the no-load EGR branch)"
        )
        return 0
    print(f"NOREPRO D6 mapped={mapped} returned={sorted(returned)} reads_d_nox={'d_nox' in names}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

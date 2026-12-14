"""Probe D3 (T-AUD-775): EF-003 description lists P0118 and P0201-P0206; its DTC row omits P0118, P0205, P0206."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "apps" / "ui"), str(ROOT / "apps" / "wired"), str(ROOT / "labs" / "comlab")]

logging.disable(logging.CRITICAL)

from registry.integration_shim import route_case_with_diagnostics  # noqa: E402


def _score(codes: list[str]) -> float | None:
    _out, diag = route_case_with_diagnostics(
        {"obd_live_data": {"shrtft1": 0.0, "longft1": 0.0}, "dtc_lab_output": {"confirmed_dtcs": codes}}
    )
    return {r["rule_id"]: r["score"] for r in diag["scored_rules"]}.get("EF-003")


def main() -> int:
    base, listed = _score([]), _score(["P0113"])
    missing = {c: _score([c]) for c in ("P0118", "P0205", "P0206")}
    if base is not None and listed is not None and listed > base and all(s == base for s in missing.values()):
        print(f"REPRO D3 EF-003 score none={base} P0113={listed} {missing} vs P0118/P0205/P0206 = {listed}")
        return 0
    print("NOREPRO D3")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

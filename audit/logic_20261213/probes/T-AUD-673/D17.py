"""Probe D17: _coc_adjust_normal_bounds produces an inverted [min > max] lambda window when target_lambda_v112 < 0.895 or > 1.155."""
from __future__ import annotations

import sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parents[4]
    p = str(root / "labs/gaslab")
    if p not in sys.path:
        sys.path.insert(0, p)

    from gaslab.dna_view import GasLabDnaView
    from gaslab.ontology_loader import load_ontology
    from gaslab.rule_engine import _coc_adjust_normal_bounds

    ontology = load_ontology()
    sig = ontology["faults"]["NORMAL_OPERATION"]["signature"]
    dna = GasLabDnaView(
        engine_displacement_liters=2.0,
        cylinder_count=4,
        number_of_banks=1,
        euro_emission_category="EURO_4",
        fuel_delivery_type="PORT_INJECTION",
        induction_type="NATURALLY_ASPIRATED",
        upstream_o2_type="NARROWBAND",
        has_catalyst=True,
        egr_equipped=False,
        target_lambda_v112=0.80,  # admitted by GasLabDnaView Field(ge=0.5, le=2.5)
        confidence="HIGH",
    )
    adjusted = _coc_adjust_normal_bounds(sig, dna)
    lo = adjusted["lambda"]["min"]
    hi = adjusted["lambda"]["max"]

    if lo > hi:
        print(
            f"REPRO D17 adjusted_lambda=[{lo}, {hi}] (min > max) for target_lambda_v112=0.80 "
            f"vs non-inverted interval min <= max"
        )
        return 0
    print("NOREPRO D17")
    return 1


if __name__ == "__main__":
    sys.exit(main())

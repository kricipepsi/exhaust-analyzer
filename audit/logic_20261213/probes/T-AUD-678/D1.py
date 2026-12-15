"""T-AUD-678 D1: a modern VIN with no decoded model year gets HORIZON_LEGACY (CHARTER B2, CHARTER.md:131).

Run from C:/4DApp/repo. Exit 0 and print REPRO when the defect shows; exit 1 and print NOREPRO when it does not.
"""
import sys

sys.path.insert(0, "labs/vinlab")

import vinlab  # noqa: E402

VIN = "WDD1770441J098476"  # case era3_014: Mercedes-Benz type code 177 (W177), engine 260.920 (M260)

dna = vinlab.decode(VIN)
horizon = dna.resolved_horizon.value
if dna.model_year is None and horizon == "HORIZON_LEGACY":
    print(f"REPRO D1 {VIN} model_year=None euro={dna.euro_emission_category} resolved_horizon={horizon} "
          f"vs expected not HORIZON_LEGACY (CHARTER B2: no silent downgrade to LEGACY for a modern VIN "
          f"with model_year=None)")
    sys.exit(0)
print(f"NOREPRO D1 model_year={dna.model_year} resolved_horizon={horizon}")
sys.exit(1)

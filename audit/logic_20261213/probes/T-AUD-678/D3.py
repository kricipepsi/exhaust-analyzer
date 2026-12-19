"""T-AUD-678 D3: a VIN with no decoded model year gets an upstream O2 type from an invented year 2000.

Run from C:/4DApp/repo. Exit 0 and print REPRO when the defect shows; exit 1 and print NOREPRO when it does not.
"""

import sys

sys.path.insert(0, "labs/vinlab")

import vinlab  # noqa: E402

VINS = [
    ("WVWZZZ1KZ0P012480", "PORT_INJECTION"),  # Volkswagen BSE, pos[9]='0' passthrough (no year)
    ("VF7SA5FR80W511081", "GDI"),  # Citroen 5FR, pos[9]='0' passthrough (no year)
]

reproduced: list[str] = []
for vin, label in VINS:
    try:
        dna = vinlab.decode(vin)
    except vinlab.YearOutOfScopeError:
        continue
    if dna.model_year is None and dna.emissions.upstream_o2_type is not None:
        reproduced.append(
            f"{vin} ({label}) model_year=None fuel={dna.fuel_delivery_type.value} "
            f"upstream_o2_type={dna.emissions.upstream_o2_type.value}"
        )

if reproduced:
    print(f"REPRO D3 {'; '.join(reproduced)} (year-less VIN received derived O2 type)")
    sys.exit(0)

print(f"NOREPRO D3 checked {len(VINS)} year-less VINs: all raised YearOutOfScopeError (no O2 type derived)")
sys.exit(1)

"""T-AUD-678 D2: an unknown model year sets downstream_o2_present=False, also on a HIGH decode of a Euro 4 car.

The decoder's own rule (decoder.py:418, OBD-II mandate) is model_year >= 1996. The applied vref.db row of this
VIN's engine (N52B30) has my_start 2005, and the car is Euro 4, so the rule gives True. At HIGH the UI uses the
decoded DNA and hides the downstream O2 input when the flag is False (apps/ui/app.py:382, :561).
Run from C:/4DApp/repo. Exit 0 and print REPRO when the defect shows; exit 1 and print NOREPRO when it does not.
"""
import sys

sys.path.insert(0, "labs/vinlab")

import vinlab  # noqa: E402

VIN = "VBANE5350ZA123456"  # BMW WMI VBA, VDS NE535 -> N52B30; year code Z (passthrough -> None)

dna = vinlab.decode(VIN)
em = dna.emissions
if dna.model_year is None and dna.confidence.value == "HIGH" and em.downstream_o2_present is False:
    print(f"REPRO D2 {VIN} confidence=HIGH euro={dna.euro_emission_category.value if dna.euro_emission_category else None} "
          f"model_year=None downstream_o2_present=False vs expected True (decoder.py:418 rule year>=1996; "
          f"vref my_start 2005, Euro 4)")
    sys.exit(0)
print(f"NOREPRO D2 model_year={dna.model_year} confidence={dna.confidence.value} "
      f"downstream_o2_present={em.downstream_o2_present}")
sys.exit(1)

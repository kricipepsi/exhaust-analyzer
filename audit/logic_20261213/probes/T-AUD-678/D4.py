"""T-AUD-678 D4: a VIN with no model year decodes at confidence HIGH, and wired then drops the DTCLab DNA view.

CHARTER B2 (CHARTER.md:130-131): model_year unknown -> DtcLabDnaView None (confidence NONE for DTCLab), and every
lab sees a consistent vin_confidence. The decoder adds no confidence flag for an unknown year (decoder.py:906).
Run from C:/4DApp/repo. Exit 0 and print REPRO when the defect shows; exit 1 and print NOREPRO when it does not.
"""
import logging
import sys

sys.path[:0] = ["labs/vinlab", "apps/wired"]
logging.disable(logging.CRITICAL)

import vinlab  # noqa: E402
from wired import composition  # noqa: E402

VIN = "VBANE5350ZA123456"  # BMW N52B30, Euro 4; year code Z (passthrough -> None)

dna = vinlab.decode(VIN)
view = composition._build_dtc_dna_view(dict(dna.to_json_payload()))
if dna.model_year is None and dna.confidence.value == "HIGH" and view is None:
    print(f"REPRO D4 {VIN} vin_confidence=HIGH model_year=None, DtcLabDnaView=None (DTCLab confidence NONE) "
          f"vs expected one consistent confidence (CHARTER B2: HIGH needs a model year, or DTCLab keeps the view)")
    sys.exit(0)
print(f"NOREPRO D4 model_year={dna.model_year} confidence={dna.confidence.value} view_is_none={view is None}")
sys.exit(1)

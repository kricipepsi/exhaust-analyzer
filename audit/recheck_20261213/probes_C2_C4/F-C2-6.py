"""F-C2-6: an RPM-confirmed GASWIKI-06B CAM_TIMING_ADVANCED vector must not become RICH_MISFIRE.

Report vector (audit/scratch/C2 test_f3) under the report's DNA and under the DNA of the fix's unit test (b22b38d8).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scratch" / "C2"))
from _c2 import R, dna, lam, run  # noqa: E402

idle, hi = R(450, 0.7, 11.5, 2.3, 25), R(200, 0.3, 13.0, 1.2, 600)
print("lambda idle/high", lam(idle), lam(hi))
for label, kw in (("report dna", {}), ("upstream WIDEBAND", {"upstream_o2_type": "WIDEBAND"}),
                  ("confidence HIGH", {"confidence": "HIGH"}),
                  ("unit-test dna", {"upstream_o2_type": "WIDEBAND", "confidence": "HIGH", "fuel_delivery_type": "PORT",
                                     "engine_displacement_liters": 2.0})):
    print(f"{label}: with 2500 -> {run(idle, dna(**kw), reading_high=hi)} | idle only -> {run(idle, dna(**kw))}")
idle18 = R(450, 0.7, 11.5, 1.80, 25)  # the fix's unit test after T-AUD-549 (O2 2.3 -> 1.80, "λ 1.055")
print("O2 1.80 vector: lambda", lam(idle18), "with 2500 ->", run(idle18, dna(), reading_high=hi))

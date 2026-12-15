# T-AUD-549 plan correction 2 (Windows Cowork, 2026-12-11; blocker B37, the one return)

Upheld: the survey moves `_CAM_MAP_IDLE` but does not list `test_rule_engine.py::test_cam_map_fallback_rejects_falling_lambda_on_euro_2`,
which reuses it. Under R1 its 2500 reading (517, 2.62, 12.37, 0.2, 300) has λ 0.9128 > new idle 0.8709: λ rises, so the
test's premise breaks.

Ruling (FIXTURE): in that test, `reading_high` becomes `_reading(hc=1150, co=3.0, co2=11.0, o2=0.0, nox=300)`. R1 λ 0.8614
(Cowork, independent R1 with the CO2-safe water term), below the idle 0.8709: CO falls 3.5 -> 3.0 and λ falls, so no
normalisation. HC 1150 stays under the Euro 2 ceiling 1200 and above the Euro 3+ ceiling 200; CO + CO2 + O2 = 14.0.
Update the docstring to: `CO falls 3.5 -> 3.0 but λ drops 0.8709 -> 0.8614 (R1): no normalisation (seeded scan vector, T-GASA-5).`
and keep the Euro 2 sentence. The assertion is unchanged.

Resume: apply `C:/4DApp/recheck/T-AUD-549/wip_r1_r5.patch` (your saved work), add this change, then continue at commit 1.
Lost alternative: keep the old idle inline for this test only (its R1 λ 0.8993 is outside the 0.75-0.88 fallback window,
so the test would pass without reaching the branch it guards).

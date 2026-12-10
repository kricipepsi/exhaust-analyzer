1. R1 — “`co_ceiling = _CAM_MAP_CO_FLOOR_2500`” — PASS. The differentiator uses the fixed 1.5% floor and the old helper is removed.
2. R2 — “`_CAM_MAP_CO_FLOOR_2500, _CAM_MAP_HC_MAX_2500, _euro_thresholds, apply_differentiators`” — PASS. The definitive match imports and uses the same floor.
3. R3 — “`test_co_high_idle_does_not_move_cam_map_floor`” — PASS. The two assertions catch an override that raises or lowers the floor. The pinned fallback test is untouched in the diff.
4. R4 — “a healthy ceiling, never the CAM_MAP rich-CO floor” — PASS. Both vocabulary rows describe the legal limit and the signature floor as specified. The GASLab edits preserve the line count.
5. Criterion 1 — “gaslab 286 passed; wired 209 passed” — PASS for the supplied suite results. The old helper returns 2.0 for the first new fixture, which makes the renamed test’s first assertion fail on the base.
6. Criterion 3 — “v7 changed 0 of 314” — PASS for the reported comparison.
7. Criterion 4 — “four CLAIMS OK; OK facts” — PASS on Cowork’s reported validation.

The review used the embedded diff and Cowork’s measurements. No tests were run. The package-wide grep, individual corpus counts, register edits, and final Git state were outside the available evidence.

APPROVE
# T-AUD-188 — delete ECUHardwareChecker and its 3 input fields (inline, Cowork; re-tiered 2 -> 1)

Branch `fix/T-AUD-188` from `fix/T-AUD-187`. Ruling T-AUD-183 (delete, ADR-0003).

## Survey
- `ECUHardwareChecker` has no production caller since T-AUD-167 (83ed7f3e): live .py hits are its module, its test,
  the composition comments and the proposal consumers only.
- OBDLiveDataPayload per_bank_trim_delta, intake_air_temp_c, throttle_pos_pct: no reader but the checker
  (rg over comlab core/analytics/registry: 0). The same names in the freeze-frame model (ingestion.py, DTC_VOCABULARY
  §12.1 keys in composition, ui_payload ff_* mapping, mock_dtc_lab) are a different, live model and stay.

## Rulings
- Re-tier 2 -> 1 inline (deletions + 4 yaml lines); Codex second review kept. Lost: lane dispatch.
- Deleted `comlab/core/ecu_hardware_checker.py` and `tests/unit/test_ecu_hardware_checker.py` (13 tests).
- ingestion.py: the 3 fields + comments and the docstring bullet. composition.py: the 3 mappings + comments.
- Proposal consumers EP-COM-04 (entries.yaml, proposals.yaml), EP-OBD-IN-05, EP-OBD-IN-08 -> `FaultAtlasRouter.route`
  with a comment, as in T-AUD-185 (the T-AUD-185 symbol test would fail otherwise).
- Tests that pass `per_bank_trim_delta` to the payload (test_fault_atlas_router helper) stay: pydantic ignores it.
- Docs (LLD/HLD §6.7, DEP-9 in CROSS_LAB, BDD, wiki 02/03/13, comlab-fusion-consumer skill, OBDLab ADR): T-AUD-190.

## VERIFICATION GATE
- ruff clean. comlab (tests registry) 920 passed, 5 skipped (933 - 13 deleted, collected at HEAD); wired 193; ui 79.
- v7 corpus vs recheck/T-AUD-148/before.json: changed 0 of 314, 223 of 314 (before 223), gained 0 lost 0.

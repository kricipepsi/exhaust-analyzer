# T-AUD-141 — ERR-CF-001 0.6 V boundary (Windows Cowork inline, 2026-12-06)

- Origin: T-AUD-116 second review. Probe (v1 router, CATALYST_OVERWHELMED, P0420 + MIL, MAP 50 kPa, load 40 %):
  0.30/0.45/0.59/0.60 V -> ERR-CF-004; 0.61+ -> ERR-CF-001 (`recheck/T-AUD-116/probe141.py`). With MAP 100 kPa
  (default), ERR-CF-003 wins at <= 0.60 V.
- Ruling: wiki overwhelmed (rich feed) downstream 0.6-0.8 V is inclusive -> ERR-CF-001 GREATER_THAN 0.6 ->
  GREATER_THAN_OR_EQUAL 0.6. Lost: keep strict (0.60 V stays a dead-cat verdict).
- Edit (branch fix/T-AUD-141, 374b45c): registry; REGISTRY_AUDIT.md:94; 2._Rule_Inventory.md:232; parametrized router
  test `test_triage_loop_catalyst_downstream_o2_boundary` (mutation to GREATER_THAN fails 0.60 only).
- Verification: comlab 649 passed, registry 559/5, v7 corpus changed 0 of 314. Second review (ds-flash): APPROVE.

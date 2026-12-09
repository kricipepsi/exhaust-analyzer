# REVIEW T-AUD-329 (tier 3, Opus 5.5 medium headless; Cowork review)

**Verdict: ACCEPT, score 3, t=1/1 (one correction by Cowork, author miss).** Phase 7 fix, operator decision
2026-12-09 (`wikiaudit/DISPUTE_DECISIONS.md` "Fuel rail pressure"): the C5 FUEL_DELIVERY_SHORTFALL branch of
`integration_shim.py::_lean_root_cause_state` fires on `w_lambda > 1.05 and pressure < 0.75 * desired`, only when the
new input `fuel_rail_pressure_desired_load_kpa` is present. The `is_port` split and 280 / 1000 / 12000 kPa are gone.
The input runs from `apps/ui/app.py` and `ui_payload.py` through `composition.py` and `ingestion.py` to the shim key map. Field
help states kPa gauge for both readings.

- Facts first (Cowork re-ran, `audit-T-AUD-329`): comlab 980 passed, 5 skipped; `pytest apps/wired` 256 passed;
  apps/ui 138 passed; new file 7 passed; step 5 prints 0. The diff matches R1-R3 line for line.
- End-to-end probe: `_build_observation` with obd_live_data {trims 0.0, lambda 1.06, actual 250, desired 400} ->
  FUEL_DELIVERY_SHORTFALL; desired absent -> not. With no idle/2500 trim the pre-existing entry guard returns None.
- Hand-back (SOFT, class SCOPE, `progress_notes/T-AUD-329.blocker.json`): upheld; author miss. The 32nd
  `_OBD_RAW_RANGES` entry breaks the count pin `== 31` in `apps/wired/tests/test_t_aud_4s_raw_obd_checked.py`, which
  the survey did not find. The implementer left it red and did not edit it (correct). Correction 1, 4f38ed2f: the file
  is added to Files to touch, and Cowork applied 31 -> 32 inline (tier 1). Sidecar `### Correction history ###`.
- Every changed path is listed in Files to touch, except Cowork's own task and sidecar edits and the header-authorised
  blocker JSON. `git status` is clean.
- Register (Cowork, `recheck/scratch/phase5/rekey2.py` + `t329_reg.py`): comlab K0282-K0284 gone; CK0248/CK0249
  retired (`retired.csv`, RULINGS CK0248 row out); CK0247 (INTERNAL, no verdict) dropped; CK0250 (lambda > 1.05)
  re-anchored to the new line (K3795, its CONFIRMED verdict kept); new CK1616 `< 0.75` actual/desired, verdict CONFIRMED
  S037: "P008A/P008A_00: (Fuel_Pressure_Desired – Fuel_Pressure_Actual) / Fuel_Pressure_Desired > 0.25" (S037.md:3489;
  P0087 the same at :3284); CK1617 NON_DOMAIN (ingestion field). CLAIMS OK (772, 832); crosscheck OK; facts OK
  (CONTRADICTED 15 -> 14); VERDICTS OK (scope T-AUD-23k).
- Not fixed here: the `rest` register group was already CLAIMS FAIL 108 on the base 08d3bbf7 (worktree measure), 128
  after this row (ui_payload/app/composition line moves). Its anchors are stale at untouched lines (K0235, K0619,
  K0420), so a partial re-key is not safe. Row T-AUD-331.
- Commits: 6418b743 fix, f831efee notes, 4f38ed2f correction 1, 5277b309 register (base 78f44f81 task file).

- Second review: Codex gpt-6.2-sol APPROVE (`recheck/codex/T-AUD-329_review.md`, prompt `T-AUD-329_prompt2.md`). The
  first answer was a bare "APPROVE" with no citation (void); the re-ask required per-criterion quotes: R1-R5 and
  criteria 1-3 MET with quoted lines, no findings. Criterion 4 NOT MET "unverified" (Files to touch was not embedded):
  re-derived by Cowork, MET (the path check above).

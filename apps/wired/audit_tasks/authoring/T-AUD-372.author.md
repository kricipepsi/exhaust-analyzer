# T-AUD-372 — authoring sidecar (Windows Cowork, 2026-12-10)

Registered as the step-5 emitter (UNCLASSIFIED when two or more non-catch-all boxes survive). Re-scoped before
dispatch to the NORMAL_OPERATION O2 edge after two Cowork rehearsals. Tier 2, Opus 5.5 medium headless (agy out).

### Verified context ###
1. Probe 1 (`recheck/scratch/t370/survey.md`): 16 of 314 v7 cases have two or more non-catch-all survivors and no
   NORMAL_OPERATION at step 5 (TIMING_RETARDED 13, FLAT_CAMSHAFT 2, WORN_PISTON_RINGS 1).
2. Probe 2 (`recheck/scratch/t370/probe2.json`): each of the 16 fails NORMAL only on O2 max 0.35 (13 cases, 0.4-0.5),
   HC max 35 (5 cases, 40-55) or CO2 min 14.5 (5 cases, 13.5-14.0); 9 fail on O2 alone.
3. Rehearsal A (emit UNCLASSIFIED for >=2 non-catch-all survivors) and rehearsal B (only when the narrowest box is not
   inside every other): both fail the same 8 designed tests (gaslab `test_rule_engine.py::
   test_worn_valve_seals_idle_hc_drops_at_2500`, `test_cam_timing_advanced_nox_rises`,
   `test_wideband_o2_bias_low_realistic_sample_is_emitted`, `test_synthetic_grid_probes.py[FLAT_CAMSHAFT-None]`,
   `test_validators.py::test_chemical_signature_30_values_emit`, reachability; wired `test_t_coma_1...::
   test_running_session_is_not_gated`, `test_t_coma_6...[YAML-PDF_4G_05-ecu_fault]`). Boxes cross by design, so the
   width tie-break is GASLab's general rule, not a fallback for odd readings.
4. Register: W1479 (ontology line 100, `0.0 – 0.35`) in fact F0275, CONFIRMED by ruling CK0537 (T-AUD-352: "NF-001
   o2 <= 0.5 stays: S023 '<.5% balanced' holds when CO < 0.5 %"). S023.md:47 and S040.md:73 (O2 0.48 at λ 1.023).
5. Rehearsal C (R1 on `audit-T-AUD-370`, then restored): gaslab 283 passed, 2 skipped, 4 deselected; comlab 1002
   passed, 5 skipped; wired 200 passed; corpus vs `20261210_093651`: only era2_017 moves (fault_family FAIL -> PASS,
   confidence PASS -> FAIL); counts fault_family 94 -> 93, confidence 131 -> 132.

### Rulings and the tradeoff that lost ###
- Emitter withdrawn (rule 8 still holds for a reading no box matches: row T-AUD-374). Lost: rehearsal A or B (would
  re-rule 8 designed, wiki-sourced tests).
- R1 O2 0.5. Lost: keep 0.35 (S023 idle chart; overlaps its 0.3-0.7 non-lit-off band, but that band's HC 75-125 fails
  NORMAL's HC max 35 anyway).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | rehearsal C: `283 passed, 2 skipped, 4 deselected` (before the NEW test) |
| step 2 | SIMULATED | `1002 passed, 5 skipped` |
| step 3 | SIMULATED | `200 passed` |
| step 4 | SIMULATED | fault_family 93, fault_code 175, state 10, confidence 132 |
| step 5 | SIMULATED | one line: era2_017 (P5) |
| step 6, step 7 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 8 | DEFERRED | empty |

### Exclusivity ###
Edits the gaslab wiki register and the facts files: one register row at a time.

### Progress hook ###
T-AUD-372: GASLab NORMAL_OPERATION O2 max 0.35 -> 0.5 (S023 balanced, S040; = NF-001); pin; corpus; W1479 re-keyed.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

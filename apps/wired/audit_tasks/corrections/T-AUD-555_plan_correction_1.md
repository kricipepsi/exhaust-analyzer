# T-AUD-555 — plan approval with corrections (Windows Cowork, 2026-12-12)

The plan in `progress_notes/T-AUD-555.md` is APPROVED as option A, with the leak decision (Decision 2) replaced by C2
below. Second review: Codex, `C:/4DApp/recheck/codex/T-AUD-555_plan_review.md` (REDESIGN): its findings 1 (a 12 % air
dilution at sum 16.1 loses its leak route) and the "preserve a suspect outcome" advice are upheld; C2 is the redesign.

### Corrections ###
- **C1 Scope (finding F1 upheld).** Option A. Add to `### Files to touch ###`: `repo/labs/gaslab/gaslab/validity_gates.py`
  (MODIFY: `triangle_gate` 16.0 -> 17.5, and its docstring), `repo/labs/gaslab/tests/unit/test_t_gasa_2_collision_validity.py`
  and `repo/labs/gaslab/tests/unit/test_t_p8_7_hc_discriminator.py` (MODIFY: move each reading's O2 so the sum lies in
  (17.5, 18]; keep every assertion). The task file carries these lines.
- **C2 Leak decision (replaces Decision 2).** Gas data plus trim cannot separate undiluted lean exhaust from light air
  dilution below the undiluted ceiling (wiki §4.4). So:
  - `_is_external_o2_suspect_leak` keeps its HC, CO and O2 conditions, reads the sum band from the ontology
    (`sum_valid_min`-independent: `16.0 < sum <= sum_external_o2_max`, the 16.0 edge kept as the dilution-evidence
    floor with its `# wiki: GAS_WIKI §4.4` comment) and adds `reading.co + reading.co2 < 15.0` (Bridge TSN 17, W1438).
  - In `classify`, the fuel-trim split (EXHAUST_AIR_LEAK if trim > 8, else SAMPLE_INVALID) runs only when the helper
    matches AND the sum is above `sum_valid_max` (17.5): undiluted exhaust cannot reach that band.
  - When the helper matches and the sum is at or below `sum_valid_max`, classification continues as normal, and a
    `VALID` sample validity is reported as `EXTERNAL_O2_SUSPECT` (warn and continue). Implement it at the line
    `validity = sample_validity(reading)`: a local flag set before it, applied once to that variable.
  - NEW test: assert chemistry not in {EXHAUST_AIR_LEAK, SAMPLE_INVALID} and validity `EXTERNAL_O2_SUSPECT` for the
    Sun MGA lean reading at fuel_trim 0.0 and 12.0, and validity `VALID` at fuel_trim None. Add a second NEW test
    with Codex's 12 % dilution reading (HC 44, CO 0.18, CO2 13.41, O2 2.51, NOx 100) at trim 12.0: validity
    `EXTERNAL_O2_SUSPECT` (the warning survives).
  - Tradeoff that lost: a light dilution (sum 16-17.5) with positive trim is no longer called a confirmed
    EXHAUST_AIR_LEAK; it is a warning. Lost alternative: the plan's sum-only band (loses even the warning) and the
    old band (calls undiluted lean exhaust a leak or invalid).
- **C3 Tests.** The three leak-band tests (`test_leak_physical_when_fuel_trim_positive` and its two siblings) move to
  the (17.5, 18] band as the plan says; their assertions stay. The wideband CO2 window 11.0 -> 12.5 follows the
  ontology arithmetic (`sum_valid_max - 5.0`); it is accepted as a derived bound, not a widened fault box. Record it
  in the RESULT.
- **C4 Out of scope (new row T-AUD-575).** The leak chemistry's CO minimum excludes heavy dilution (40 % air: CO 0.03);
  do not change the CO bound here.
- **C5 Report** the corpus and register steps exactly as R3 and R4 of the task say; R5 still binds.

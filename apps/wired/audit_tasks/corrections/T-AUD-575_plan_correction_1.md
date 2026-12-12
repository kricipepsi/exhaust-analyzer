# T-AUD-575 — plan approval with corrections (Windows Cowork, 2026-12-12)

The plan in `progress_notes/T-AUD-575.md` is APPROVED as approach A with E = 12.0. Second review: Codex,
`C:/4DApp/recheck/codex/T-AUD-575_plan_review.md` (PROCEED AFTER CORRECTIONS); each finding below is upheld.

### Corrections ###
- **C1 Edge test.** Add test (h): a sample otherwise like (g) but with CO + CO2 exactly 12.0 (CO 0.02, CO2 11.98,
  O2 5.5, HC 45, NOx 30). The waiver does not apply (`<`, not `<=`); assert the classification the base gives (probe
  it on the base and record it in the note). Add mutant M6 (`<` -> `<=` in `_leak_co_floor_waived`), which must fail (h).
- **C2 Preservation test.** Add test (i): a leak with CO inside the old band and CO + CO2 above the edge (CO 0.3,
  CO2 12.5, O2 4.5, HC 60, NOx 30). Assert the base classification (probe and record it); approach A must not change it.
- **C3 Citation and margins.** The ontology comment cites P5 directly (`undiluted CO2 at lambda 1.05-1.15 is
  12.53-14.31 %, T-AUD-528 463/Q02; E = 12.0 sits below that range`); drop the lambda 1.20 claim. In the note, the
  false-fail edge is about 18.6 % added air on the stoichiometric sample, not 15 %.
- **C4 Mutants as measured.** Record the test each mutant actually fails (M1 included); a prediction that does not
  hold is written as measured, not adjusted.
- **C5 Same test selection.** Run the gaslab suite with the same command before and after (Verification step 1) and
  report passed, skipped and deselected for both.
- **C6 Population.** In the note, state per path which `classify` call reaches it (operating state filter of the
  bound match versus the two helpers) and the routing effect test (e) shows (the fuel-trim branch).
- **C7 Hand-back stops.** R6 stands as written: a pre-existing test that fails, a case that goes PASS -> FAIL, or a
  GONE line stops the row. A CHANGED line outside the two P1 lines is settled before `--apply`.

# T-AUD-971 correction 2: result revision (Cowork, 2026-12-16)

Second result review `C:/4DApp/recheck/reviews/T-AUD-971_review.md` (read-only Opus 5.5 medium, REVISE, one finding).
Cowork re-derived it on `e75a57b6`: `GasReading(hc=60, co=0.31, co2=13.1, o2=4.5, nox=50)`, NARROWBAND, STABILIZED_IDLE,
no trim -> `(LEAN_MIXTURE, EXTERNAL_O2_SUSPECT)`; trim 0 -> SAMPLE_INVALID; trim 10 -> EXHAUST_AIR_LEAK. Base: leak.

The gap is in R4 (Cowork's ruling): "undiluted" was defined by CO + CO2 only. Undiluted exhaust cannot reach a triangle
sum above `sum_valid_max` 17.5 (`rule_engine.py:356-363`, T-AUD-555; `gas_lab_ontology.yaml:23`).

- **Fix (binding).** `_is_undiluted_lean_mixture` also requires `reading.co + reading.co2 + reading.o2 <= sum_valid_max`,
  read from the ontology with the same lookup and cited fallback as `_definitive_match` (no new literal).
- **Test (f).** In `test_t_aud_971_rich_lean_widening.py`: no trim, STABILIZED_IDLE, both sensors, the readings
  hc 60 co 0.31 co2 13.1 o2 4.5 and hc 100 co 0.45 co2 13.2 o2 4.3 (sums 17.91, 17.95) stay `EXHAUST_AIR_LEAK`
  (4 cases: n = 33; Verification step 2 after-count 467 + 33 + 4 = 504). Record that (f) fails before the fix.
- **Mutant:** drop the sum condition -> (f) fails.
- Everything else in commits `44ba1231` and `e75a57b6` stands. Add commits; do not rewrite history. Update the note
  and the RESULT (step counts, mutant list, this correction).

Lost alternative: accept and register a follow-up row (the defect is new in this row's diff and the fix is one line).

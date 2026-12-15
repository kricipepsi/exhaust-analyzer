# REVIEW T-AUD-534 — EGR_STUCK_OPEN idle CO box low (W1653)

Verdict: ACCEPT, score 5.

Facts measured by Cowork: commits efb6f79f (ontology 1 line, wiki 06b table cell, pin test, re-pointed test),
0899cbbb (register), ef6d8cfc (note/RESULT). gaslab pytest `291 passed, 3 skipped, 4 deselected`; apps/wired `212 passed`;
check_claims --scope wiki CLAIMS OK; facts check OK; tree clean; corpus 0 of 314 moved.

Re-pointed test (R2, bounded choice): `test_raw_score_monotone_in_corroboration` now pairs LEAN_MIXTURE (5 channels)
against EGR_STUCK_OPEN (4), both SPECIFIC; it keeps the EGR side and the egr_equipped DNA and asserts the same two
inequalities, so the property is tested as strongly as before. Checked against R1 and the ruling, not the pass count.

Second review: Codex gpt-6.2-sol medium, `C:/4DApp/recheck/codex/T-AUD-534_review.md`, VERDICT APPROVE, no findings.

Cowork after acceptance: W1653 CONFIRMED after fix (RULINGS.csv); facts CONFIRMED 437, CONTRADICTED 15.

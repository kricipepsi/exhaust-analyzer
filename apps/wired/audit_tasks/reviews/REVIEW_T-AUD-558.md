# REVIEW T-AUD-558 — rings idle HC 0-100 -> 100-300 (W1611)

Verdict: ACCEPT, score 5.

Facts measured by Cowork: commits 87d5fc13 (ontology 1 line, pin test, R2 test), 68eb6bf2 (register C1447, W1611
value), 6de9c669 (note/RESULT). gaslab pytest `293 passed, 3 skipped, 4 deselected`; apps/wired `212 passed`;
check_claims --scope wiki CLAIMS OK; facts check OK; tree clean; corpus 0 of 314 moved.

R2 changes an expectation: `test_returns_all_matching_candidates` now asserts WORN_PISTON_RINGS is NOT a candidate for
a healthy idle (HC 15), and `len >= 4`. Checked against R2 and the ruling (worn rings raise idle HC): correct.

Second review: Codex gpt-6.2-sol medium, `C:/4DApp/recheck/codex/T-AUD-558_review.md`, VERDICT APPROVE, no findings.

Cowork after acceptance: W1611 CONFIRMED after fix (RULINGS.csv); facts rebuilt.

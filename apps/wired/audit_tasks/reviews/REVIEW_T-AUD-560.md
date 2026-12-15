# REVIEW T-AUD-560 — GDI carbon O2 0-0.5, λ 0.85-1.0 (W1585)

Verdict: ACCEPT, score 5.

Facts measured by Cowork: commits 62df6847 (ontology 2 lines + pin test), 17ce1919 (register C1407/C1409; W1585,
W1587 values), 751ecdb1 (note/RESULT). gaslab pytest `294 passed, 3 skipped, 4 deselected`; apps/wired `212 passed`;
check_claims --scope wiki CLAIMS OK; tree clean; corpus 0 of 314 moved. The λ floor 0.85 sits above the
VACUUM_REGULATOR_DIAPHRAGM_RUPTURE box (< 0.85), so the two do not overlap.

Second review: Codex gpt-6.2-sol medium, `C:/4DApp/recheck/codex/T-AUD-560_review.md`, VERDICT APPROVE, no findings.

Cowork after acceptance: W1585 CONFIRMED after fix (RULINGS.csv); facts rebuilt.

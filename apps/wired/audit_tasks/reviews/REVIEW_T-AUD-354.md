# REVIEW T-AUD-354 (exhaust_leak FIX slice; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits ef16f1dd, 5a27f135, 22f592ef on
`audit-T-AUD-354` (base 8b0113d6).

## Facts re-derived (before the RESULT)
- Rule diff: EL-001 longft1 `8.0` -> `10.0` (S030); EL-003 hc `ge 200.0` row deleted (operator DISPUTE ruling, S032)
  and its description now states dilution lowers HC/CO/CO2 and raises O2 (S032); "by HC elevation" clause dropped.
- Verification re-run: comlab `998 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK (comlab 753/807, one
  claim retired); facts OK (CONFIRMED 117 -> 118, CONTRADICTED 2 -> 1, PARTLY 268 -> 267); corpus counts unchanged,
  21 cases differ only in sibling lists; tree clean.
- No hand-back. Fact ids after F0182 renumber (facts.py by design; rulings anchor on claims).

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-354_review.md`): APPROVE WITH CORRECTIONS.
- F1 crosscheck `line` column stale for CK0407-CK0409: confirmed but not this row's (R6 names value and note; 230 rows
  already drift). Registered as T-AUD-362 (sync the crosscheck line column from the claims registers).

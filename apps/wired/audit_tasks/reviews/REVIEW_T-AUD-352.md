# REVIEW T-AUD-352 (no_fault FIX slice; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits 459c03c3, 842fd49a, 85b76ce5 on
`audit-T-AUD-352` (base 9a20641e).

## Facts re-derived (before the RESULT)
- Rule diff: NF-002 co `le 0.05` -> `le 0.1` (operator ruling: above the 0.06 % MPE; S023 lower edge); nothing else.
- Verification re-run: comlab `996 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  114 -> 116, PARTLY 271 -> 269); tree clean. RULINGS CK0535 (carrying CK0544) and CK0537 CONFIRMED; F0274 CONFIRMED.
- v7 corpus: state 8 -> 10; CSV-068 and YAML-CSV68 move exhaust_leak -> no_fault, both FAIL before and after
  (oracle LC-002 with perfect gas readings: oracle review added to T-AUD-360).
- Hand-back B22 (soft STALE-ANCHOR): one ruling per fact; owner Cowork (spec keyed CK0544 instead of the fact anchor).

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-352_review.md`): APPROVE WITH CORRECTIONS.
- F1 crosscheck CK0544 note still names `≤ 0.05`: declined, append-only note history (as T-AUD-339/346/351).

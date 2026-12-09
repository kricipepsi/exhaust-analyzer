# REVIEW T-AUD-342 (lean_condition FIX slice; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits f457d1e1, f28ecd2e, fc610660 on
`audit-T-AUD-342` (base dea455e6).

## Facts re-derived (before the RESULT)
- Rule diff: LC-001 shrtft1 ge 5.0 -> 10.0, LC-002 longft1 ge 3.0 -> 10.0, LC-003 longft1 ge 8.0 -> 10.0 (S030 +10 %
  onset); nothing else.
- Verification re-run: comlab `989 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  98 -> 101, PARTLY 287 -> 284); tree clean.
- v7 corpus: fault_family 91 -> 95, fault_code 172 -> 175, state 7 -> 8. 32 cases differ; 7 change family
  (6 lean_condition -> exhaust_leak, EXT-233 lean_condition -> no_fault); CASE-012, CASE-036, EXT-205 go PASS -> FAIL.
  Honest delta under R5 (those cases passed only through a trim edge below the S030 onset); no refit.
- No hand-back.

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-342_review.md`): APPROVE, no findings.

## Registered
T-AUD-360: the 3 PASS -> FAIL synthetic cases (now won by EL-001) and the stale CK0442 crosscheck verdict MISMATCH.

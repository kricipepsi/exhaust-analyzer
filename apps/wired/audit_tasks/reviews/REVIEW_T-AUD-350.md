# REVIEW T-AUD-350 (vacuum_leak FIX slice; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits 194592ee, 194049f9, e2b6fa28 on
`audit-T-AUD-350` (base ac2757b6).

## Facts re-derived (before the RESULT)
- Rule diff: VL-001 map_kpa `gt 40.0` -> `gt 50.0` (S036), VL-002 longft1 `ge 8.0` -> `ge 10.0` (S030); nothing else.
- Verification re-run: comlab `994 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  111 -> 113, PARTLY 274 -> 272); corpus: 0 of 314 cases differ; tree clean.
- No hand-back. The corpus does not exercise these edges (tests pin them).

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-350_review.md`): APPROVE, no findings.

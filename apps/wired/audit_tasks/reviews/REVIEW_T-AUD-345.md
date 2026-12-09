# REVIEW T-AUD-345 (integration_shim C2 rich edge; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits d8377a51, 9adcb541, 11848da7 on
`audit-T-AUD-345` (base 66808a22).

## Facts re-derived (before the RESULT)
- Code diff: `integration_shim.py` one line, `is_rich = c2_idle_trim <= -10.0` -> `<= -15.0` (S029/S030; mirrors the
  +15 % lean edge); NEW `test_t_aud_345_c2_rich_edge.py`.
- Verification re-run: comlab `992 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  107 -> 110, PARTLY 278 -> 275); tree clean.
- v7 corpus: fault_family 94 -> 96, confidence 133 -> 132; EXT-217 (-> misfire) and case_015 (-> sensor_fault) leave
  rich_mixture, both FAIL before and after (idle totals -14.3 / -13.8 %, now inside the healthy band). Honest delta, R5.
- No hand-back. CK0268's LTFT band part stays with T-AUD-357 (queued).

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-345_review.md`): APPROVE, no findings.

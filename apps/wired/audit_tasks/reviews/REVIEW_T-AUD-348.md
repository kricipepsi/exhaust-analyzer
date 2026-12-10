# REVIEW T-AUD-348 (sensor_fault SF-003 pegged-rich gate; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits 9cba5a1e, a6d40fb2, 08b03989 on
`audit-T-AUD-348` (base 65fb2480); Cowork correction 02cfb17b.

## Facts re-derived (before the RESULT)
- Rule diff: SF-003 o2_voltage `0.85` -> `0.9` and its description (agrees with wiki OW0079 `> 0.90` and the OBDLab
  normalizer); existing pins in T-AUD-61/105/108 tests moved to 0.90.
- Verification re-run: comlab `1000 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  119 -> 120, PARTLY 267 -> 266); corpus 0 of 314 differ (v7 has no o2_voltage input; the unit pins cover SF-003).
- Hand-back B24 (soft STALE-ANCHOR): CK0638 is the value-line claim; owner Cowork. CK0638's ruling (no duration or
  switching test) stays open.

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-348_review.md`): APPROVE WITH CORRECTIONS.
- F1 crosscheck CK0635/CK0638 `wiki_value` `> 0.85` while OW0079 is `> 0.90` (`obdlab_wiki_claims.csv:80`):
  confirmed, fixed in 02cfb17b; comlab CLAIMS OK, facts OK after.

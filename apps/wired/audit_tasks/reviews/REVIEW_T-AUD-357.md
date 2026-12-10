# REVIEW T-AUD-357 (cam_timing CT-005 FIX slice; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits d705c4bd, ed718771, d9e08d44 on
`audit-T-AUD-357` (base 9a5f7d32).

## Facts re-derived (before the RESULT)
- Rule diff: CT-005 ltft_b1 `in_range -5.0..5.0` -> `-8.0..8.0` (S030 good LTFT 5-8 %) and its description; nothing else.
- Verification re-run: comlab `999 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (counts
  unchanged: F0101 was already CONFIRMED through CK0268); corpus counts unchanged, 1 case differs in its sibling list;
  tree clean.
- Hand-back B23 (soft STALE-ANCHOR): same author defect as B22; owner Cowork.

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-357_review.md`): APPROVE WITH CORRECTIONS.
- F1 crosscheck CK0322/0325/0326 verdict MATCH against comlab wiki CW0086 `±0–5 %` (healthy) while the code is now
  ±8 %: confirmed (`comlab_wiki_claims.csv:87`). The wiki is the stale side (S030). Registered T-AUD-363.
- F2 crosscheck `line` column stale: confirmed; T-AUD-362 covers it.

## Registered
- T-AUD-363: comlab wiki CW0086 healthy trim band ±0–5 % -> S030, and its crosscheck verdicts.
- T-AUD-364: EXT-209 shows CT-005's sibling score 0.9 above its `confidence_ceiling` 0.85 (implementer's note).

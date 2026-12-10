# REVIEW T-AUD-361 (misfire MF-004 hc; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits 72065ce1, 442a0ccc, 8c097ebf on
`audit-T-AUD-361` (base 4e5e379b); Cowork correction after review.

## Facts re-derived (before the RESULT)
- Rule diff: MF-004 hc `lt 50.0` -> `le 35.0` (S023 = W0402, as CF-002); nothing else.
- Verification re-run: comlab `1001 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK; corpus 0 of
  314 differ; tree clean. RULINGS: the CK0524 sentence went on F0134's anchor row CK0352 as the spec said (no new row).
- No hand-back.

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-361_review.md`): APPROVE WITH CORRECTIONS.
- F1 CK0524 crosscheck verdict still MISMATCH: confirmed as stale, but the reviewer's cause is wrong. The member
  verdict `CK0524=CONTRADICTED` in F0134 comes from `verdicts.csv:96` (audit history), not from the crosscheck. Fixed
  in the Cowork correction with the two other phase 7 rows whose code now equals the wiki (CK0352 W0402 0–35, CK0442
  OW0239 > +10); CK0544 (≤ 0.1 vs W0185 0.1–0.3) left for T-AUD-360's judgement. Facts rebuild changed only the
  mismatch notes of F0134 and F0210; status counts unchanged.

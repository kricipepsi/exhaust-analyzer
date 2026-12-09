# REVIEW T-AUD-346 (catalyst_failure FIX slice; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits a9e914e3, 84809b22, 3709998e on
`audit-T-AUD-346` (base cb265a30); Cowork correction 70c4be64.

## Facts re-derived (before the RESULT)
- Rule diff: CF-002 hc `lt 50.0` -> `le 35.0` (S023 healthy warm-idle HC 0-35 ppm, = W0402); nothing else.
- Verification re-run: comlab `993 passed, 5 skipped`; apps/wired `200 passed`; 4x CLAIMS OK; facts OK (CONFIRMED
  110 -> 111, PARTLY 275 -> 274); corpus counts unchanged, 1 case differs only in its sibling list; tree clean.
- No hand-back.

## Second review
Codex gpt-6.2-sol medium, full embedded diff (`C:/4DApp/recheck/codex/T-AUD-346_review.md`): APPROVE WITH CORRECTIONS.
- F1 the NEW test's docstring said `< 50` "sat inside the healthy band": confirmed (it also admitted 35-50 ppm, above
  the band). Fixed by Cowork in 70c4be64 (docstring only; test file 26 passed).

## Registered
- T-AUD-361: F0134 reads CONFIRMED through the CK0352 ruling, but member CK0524 (misfire.json MF-004 hc `< 50.0`) still
  holds the old edge (implementer's risk note, re-derived from FACTS.csv). Fix MF-004 and make `facts.py check` refuse a
  CONFIRMED ruling while another code member of the fact still carries a CONTRADICTED verdict.

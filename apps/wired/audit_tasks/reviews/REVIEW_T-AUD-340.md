# REVIEW T-AUD-340 (mechanical_wear FIX slice; Cowork 2026-12-09)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless (agy out). Commits 75a91e0b, 0038c187, b53f5ead,
9a2cb966 on `audit-T-AUD-340` (base 12add0cc; ab7977f7 is Cowork's T-AUD-349 facts rebuild, cherry-picked in).

## Facts re-derived (before the RESULT)
- Verification re-run: comlab `987 passed, 5 skipped` (base 986 + the NEW test); apps/wired `200 passed`; v7 corpus
  per-dimension counts equal to base run 20261209_233704 and the per-case compare prints no case (`compared 314`);
  `check_code_claims` four CLAIMS OK; `facts check` OK (CONFIRMED 91 -> 94, PARTLY 296 -> 291, OPEN 1192 -> 1193);
  `git status --porcelain` empty.
- Rule diff: MW-003 ect_c 95.0 -> 110.0 and description (v1/v2 clause gone); MW-007 nox row deleted, P0313/P0314/P0316
  appended, description updated; MW-009 co 0.15 -> 0.1. Nothing else changed.
- Register: CK0464/CK0466 `> 110.0`, CK0482 `P0300-P0314 and P0316`, CK0502 `< 0.10` (line 410); CK0465 and CK0487
  retired with reasons; RULINGS CK0464/0482/0502 CONFIRMED as stale verdicts. CK0465 retirement follows T-AUD-339 (CK0304).
- Hand-back B21 (soft STATE-MISMATCH): Cowork's own dirty PROGRESS.md at launch; upheld, owner Cowork.

## Second review
Codex gpt-6.2-sol medium, embedded prompt (`C:/4DApp/recheck/codex/T-AUD-340_review.md`): APPROVE WITH CORRECTIONS.
- F1 "CK0512 dropped from claims_comlab.csv": rejected. `claims_comlab.csv:411` holds CK0512 at rule line 464
  (`"base_weight": 0.9`); the prompt's diff was cut at 60 lines by Cowork, so the reviewer saw only the `-` line.

## Open, not this row
- F0250 (wiki W0420 NOx `< 50 ppm` and others) is now OPEN without a code member: the wiki NOx floor is T-AUD-358.
- The corpus exercised none of the changed rows; the values are pinned by tests only.

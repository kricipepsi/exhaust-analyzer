# REVIEW T-AUD-362 (crosscheck line sync; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless. Commits fef53963, 72a238e1, a75b5908 on
`audit-T-AUD-362`; Cowork correction after review.

## Facts re-derived
- Data commit: a cell-by-cell compare of the three CSVs against the base shows 318 `line` cells changed (comlab 230,
  obdlab 23, vinlab 65) and 0 other cells. After: 0 drift in all five crosscheck files.
- `check_code_claims.py` R3 check active: 4x CLAIMS OK. `resync_register.py` dry run prints `crosscheck rows 0` on HEAD.
- P1 (CK0313-CK0319 not in any claims file; CK0315/0318/0319 also not in retired.csv): listed, left for Cowork
  (registered with T-AUD-366).

## Second review
Codex gpt-6.2-sol medium, embedded code diff (`C:/4DApp/recheck/codex/T-AUD-362_review.md`): APPROVE WITH CORRECTIONS.
F1-F3 (StopIteration on a blank line, a matching continuation line, `""` -> `170"170"170`) all sit in the text-edit
fallback, which no file used (all five round-trip); F4 (files written one by one before the claims). Confirmed by
reading. Fixed by Cowork: the fallback is gone; a file that needs a change and does not round-trip is refused
(SystemExit, nothing written); all files are prepared before any is written. Third test now pins the refusal; 3 passed;
ruff clean; 4x CLAIMS OK.

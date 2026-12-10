# REVIEW T-AUD-366 (dangling CT-004 crosscheck rows; Cowork inline, tier 1, 2026-12-10)

**Verdict: ACCEPT, score 1, t=1/1.** Inline (a dispatch would cost more than the work). Data row: no second review.

## Facts
- `git log -S` on `claims_comlab.csv`: CK0313-CK0319 all left in 8ecb31f6 (T-AUD-326, CT-004 retired whole by operator
  decision 2026-12-09); CK0313/0314/0316/0317 got retire lines, the three internal parameters CK0315/0318/0319 did not.
- Convention: 47 of 51 retired code claims have no crosscheck row; the 4 exceptions were these CT-004 rows.
- Change: the 7 crosscheck rows removed; retire lines for CK0315/0318/0319 added. 4x CLAIMS OK; facts OK (unchanged).

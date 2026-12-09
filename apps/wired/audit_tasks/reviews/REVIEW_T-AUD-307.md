# Review T-AUD-307 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Defect found at T-AUD-306: `check_verdicts.py` failed on every scope with 19 `not a claim in any register` errors.
The register resyncs dropped the claims but left their verdicts: 17 in T-AUD-211 (7e1e9ce9), RK0416 in T-AUD-212
(b6d94e5a), CK0468 in T-AUD-218 (550a061b) (`git log -S`). Fix: 19 rows in `wikiaudit/retired.csv` (the T-AUD-24b
mechanism: verdict kept as history). check_verdicts `--scope scope/T-GASA-27.txt`: FAIL 19 -> `VERDICTS OK`.
Commit a2fd134b on audit-T-AUD-306. Lost alternative: deleting the 19 verdicts (loses the history).

Score 1/5. Reviewer: Cowork.

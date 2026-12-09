# Review T-AUD-310 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

`ruling.py merge 2026-12-09` on `audit-T-AUD-310` (stacked on audit-T-AUD-309), commit 14fb9fe2:
- All nine RULING files re-checked OK; `merged 158 verdicts (CONFIRMED=9 PARTLY=149), 36 sources`.
- `check_verdicts.py --scope scope/T-AUD-310.txt` (the 158 non-OPEN claims): `VERDICTS OK ... claims 158`,
  `sources 86 primary 12`. Existing scope `T-GASA-27`: still `VERDICTS OK`.
- Spot check: S088/S089 rows carry `local:L0804`/`local:L0808` and the T-AUD-309 titles; W1320 -> S083 (L0715) with
  the note prefix `[local L0715 tier B]`; sources/S070.md holds quoted lines with their line numbers.
- 45 OPEN claims are not in verdicts.csv; they are in `local_ruling/LEFTOVERS.csv` (T-AUD-311) with the 72 VOID.
- Known for harmonization phase 1: four works sit under two S ids each (PDF + .md copy; REVIEW_T-AUD-309).

Score 1/5. Reviewer: Cowork (merge tool output and check_verdicts).

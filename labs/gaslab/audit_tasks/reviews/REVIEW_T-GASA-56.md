# Review T-GASA-56 (inline, Cowork; tier 1, no task file) — ACCEPT 2026-12-09

Row: re-sync `wikiaudit/candidates.csv` C0116, C0237, C0394 and their claims after the T-GASA-22/23 wiki edits
(thermal NO onset ~2500 °F / ~1370 °C -> ~1800 K / ~1500 °C).

## Facts
- Writer `C:/4DApp/recheck/scratch/overnight/write_t_gasa_56.py` (exact line replacements; no other row rewritten):
  3 candidates get the new line text and sha1[:10]; W0076 ~1800 K, W0077 ~1500 °C, W0220 above ~1800 K,
  W0221 ~1500 °C (same_as W0077), W0459 ~1800 K (same_as W0076); suspect cell names the re-sync.
- `python -I -X utf8 check_claims.py --scope all`: `CLAIMS OK scope=all candidates 1168 covered claims 1692` (was
  `CLAIMS FAIL 3 error(s)`, the three drift errors). `check_verdicts.py --scope scope/T-GASA-27.txt`: only the 19 known
  base errors. No verdict exists on the five claims.
- Not verified here: the paper that states "typically above 1800 K" (Sufe & Sroka 2026, gasoline and biogas, 102
  biogas hits) is outside the petrol-only check set and was removed from `papers.txt`, so W0076/W0077 stay without a
  verdict.

## Branch
`audit-T-GASA-56` is cut from `audit-T-GASA-55` and merges `audit-T-GASA-27` (ledger conflict resolved: rows 30-55
from the 55 line, the T-GASA-56 row from the 27 line). It holds every T-GASA row of the night (25-27, 30-56):
merge this one tip.

Score 1/5. Reviewer: Cowork (register row: no second model).

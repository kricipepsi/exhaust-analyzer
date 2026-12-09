# T-AUD-347 — authoring sidecar (Windows Cowork, 2026-12-09, overnight pre-author)

Input: `RULINGS.csv` CK0646 (SF-004 maf >= 3.5) and CK0447 (LC-003 maf < 3.5), both FIX "scale by displacement:
about 1 g/s per litre at warm idle (S019); 2-7 g/s healthy span (S020)". The ledger row asked for a survey first
(tier 3 build); this row is that survey, tier 2, Opus 5.5 medium headless.

### Verified context ###
1. `git grep -n '"pid": "maf"' -- labs/comlab/registry/rules` printed `lean_condition.json:121` and
   `sensor_fault.json:179` (2026-12-09, `audit-T-AUD-336`).
2. `git grep -n -i displacement -- labs/vinlab/vinlab/models.py labs/comlab/comlab/schemas/*.py labs/comlab/registry/integration_shim.py`
   printed `ingestion.py:92` (`Field(gt=0, le=10.0)`), `models.py:193` (`= 0.0`) and `models.py:268`; nothing in
   `integration_shim.py`. So no displacement reaches the rule engine today (hypothesis; Q2 settles it).

### Rulings and the tradeoff that lost ###
- Survey first, build after. Lost: one tier-3 build row now (the input path is unknown, so its plan would be a guess).
- CK0447 moved here from T-AUD-342 (same displacement input). Lost: a fixed new MAF edge in the lean slice.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | six headings `## Q1`..`## Q6` |
| step 2 | DEFERRED | the three created paths |

### Exclusivity ###
Read-only: it can run beside nothing else on the lane, but touches no shared file.

### Progress hook ###
T-AUD-347: MAF-per-displacement survey (Q1-Q6) for CK0646/CK0447; build row follows.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

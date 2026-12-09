# T-AUD-355 — authoring sidecar (Windows Cowork, 2026-12-09, overnight pre-author)

Input: `RULINGS.csv` W0126 (CONTRADICTED, dispute FIX, wiki only). Tier 1 on Opus 5.5 medium headless (agy out).

### Verified context ###
1. P0: `grep -n "^| EURO 2 |" labs/gaslab/wiki/02_combustion_foundations.md` printed
   `141:| EURO 2 | 0.5 % | 1200 ppm | type-approval limits |` on `audit-T-AUD-336`, 2026-12-09.
2. W0126 candidate: `labs/gaslab/audit_tasks/wikiaudit/candidates.csv` C0158 at `labs/gaslab/wiki/02_combustion_foundations.md` line 141;
   claim `claims.csv` W0126 (value 1200, condition `2500 rpm, Euro 2`).
3. The `wiki` register of `resync_register.py` covers `labs/gaslab` (`REGISTERS["wiki"]`).
4. S009 row of `sources.csv`: DVSA in-service emission standards, 19th edition (PRIMARY_REGULATOR).

### Rulings and the tradeoff that lost ###
- 200 ppm with the S009 condition in the Source column. Lost: an empty cell (as EURO 1), which drops a value the
  source states.
- W0406 (NOx) split to T-AUD-358: it has an ontology twin GASLab may read. Lost: one wiki row for both.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | the R1 line at 141 |
| step 2, step 3 | DEFERRED | four `CLAIMS OK`; `OK facts` (both OK on `audit-T-AUD-336` after T-AUD-336) |
| step 4 | DEFERRED | empty |

### Exclusivity ###
Phase 7 rows share `RULINGS.csv` and `FACTS.csv`: one at a time.

### Progress hook ###
T-AUD-355: wiki W0126 EURO 2 HC 1200 -> 200 ppm (S009); register re-keyed.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

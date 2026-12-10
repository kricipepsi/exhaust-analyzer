# T-AUD-358 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: the ledger ruling of T-AUD-358 (NOx idle 50 ppm design band; local literature L0127/L0130/L0206 near 0 ppm).
Tier 2, Opus 5.5 medium headless (operator 2026-12-09: Opus for tier 2 while agy is out).

### Verified context ###
1. `gas_lab_ontology.yaml:101` NORMAL_OPERATION: `nox: { min: 0,   max: 100 }`.
2. `labs/gaslab/wiki/05_fault_atlas_part_a.md:39` `NOₓ < 100 ppm`; `:158` `NOₓ < 100,` (candidates C0377, C0429).
3. Register: W0406, W0526 (`< 100`), W1480 (`0 – 100`), all in fact F0276 with CK0538/CK0547; F0276 status PARTLY,
   conflict `CK0538=W0406 CK0547=W0406`.
4. Base `audit-T-AUD-358` at `141ba57e`: gaslab 285 passed, 2 skipped, 4 deselected; comlab 1002 passed, 5 skipped;
   apps/wired 200 passed (Cowork, 2026-12-10).
5. The 2026-12-10 scan of the new automotive.db sources (L0913-L0962) gives no numeric idle NOx: the basis is unchanged.

### Rulings and the tradeoff that lost ###
- R1 per the task file. Lost: keep 100 ppm (looser than the code, no source number).
- Step 5 uses the None-safe verdict read (T-AUD-369 blocker B: three rows have a null verdict) and adds confidence,
  because the rehearsal's only move was a confidence move.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | ledger rehearsal 2026-12-10: nox max 100 -> 50, gaslab green |
| step 2 | SIMULATED | same rehearsal: comlab green |
| step 3 | SIMULATED | same rehearsal: apps/wired green |
| step 4 | SIMULATED | 1 case moves: CSV-121 confidence PASS -> FAIL |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6 | DEFERRED | four `CLAIMS OK` |
| step 7 | DEFERRED | `OK facts` |
| step 8 | DEFERRED | empty |

### Exclusivity ###
Edits the gaslab wiki register and the facts files: one register row at a time.

### Progress hook ###
T-AUD-358: GASLab NORMAL NOx max 100 -> 50 (ontology W1480, wiki W0406/W0526); pin; corpus; register re-keyed.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

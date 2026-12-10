# T-GASA-57 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-GASA-20 (deferred residual of T-GASA-19: "rule before fixing"). Split strictly: part 1 is the
`co_high_idle` override (this row); GK0091/GK0094 become their own row. Tier 2, Opus 5.5 medium headless (agy out).

### Verified context ###
1. `_rich_co_ceiling` (`resolution.py` lines 100-112 at dbb92689) returns `dna.co_high_idle` when
   `dna.confidence == "HIGH"`, else `_CAM_MAP_CO_FLOOR_2500` (1.5). Callers: `resolution.py` CAM_MAP branch,
   `rule_engine.py` rich fallback (`co_ceiling <= reading_high.co <= 4.5`).
2. HIGH is reachable live: `vinlab/decoder.py` `_compute_confidence` returns HIGH when no confidence flag is set.
   The v7 corpus decodes PARTIAL for every VIN (survey T-AUD-347 Q4), so the corpus cannot move.
3. GAS_VOCABULARY §11 (gaslab docs line 493, semantic copy line 431) maps `co_high_idle` -> `mild_rich.max` at
   2500 rpm; rule 7 (line 579) says confidence is read only for this override, but `ranking.py` also reads it.

### Rulings and the tradeoff that lost ###
- Ruling (Cowork 2026-12-10): a CoC 2-speed-idle CO limit is a legal ceiling for a healthy car; it never sets the
  lower bound of a rich fault signature (same defect class as T-GASA-FEURO / T-GASA-19). The CAM_MAP floor is always
  1.5 % (W0704: CO 1.5-4.5 % at 2500 rpm). Lost: keeping the override (it admits near-healthy CO, e.g. 0.3 %, as a
  cam-timing fault on every HIGH-confidence VIN). Lost too: re-mapping `co_high_idle` to a healthy 2500 rpm ceiling
  (no reader for it today; minimum code).
- Plan NONE: the rehearsal settled every choice. Lost: a plan round trip.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | `C:/4DApp/recheck/T-GASA-57/apply_sim.py` (R1-R2) applied, restored by `git checkout`: gaslab `1 failed, 285 passed, 2 skipped, 4 deselected` (only P1's test); wired `209 passed`. Base gaslab `286 passed, 2 skipped, 4 deselected` |
| step 3, step 4 | SIMULATED | run `20261210_174505` vs base `20261210_174426`: `changed 0 compared 314`; counts 85/149/7/112/75/5 |
| step 5, step 6 | DEFERRED | four `CLAIMS OK` after R6's resync; `OK facts` |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Touches gaslab resolution/rule_engine, the gaslab vocab and the gaslab-code and wiki registers: no other row may run beside it.

### Progress hook ###
T-GASA-57: CAM_MAP rich-CO floor always 1.5 % (W0704); co_high_idle override removed; vocab §11 fixed.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; rehearsed; no contradiction grep hit).

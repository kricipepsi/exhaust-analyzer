# Sidecar: T-AUD-974 (Cowork, 2026-12-16)

### Verified context ###
- IGNITION_MISFIRE `gas_lab_ontology.yaml:135-144`; RICH_MISFIRE `:159-168`; collision rule `:37-53`; masking `:55-62`.
- Rule order `rule_engine._definitive_match`: masking (hc > 1000, o2 > 3, nox < 50 -> IGNITION) before the cam rule,
  the RPM routes and the collision rule (rich arm lambda < 1.0 and co > 1.0).
- Wiki `05_fault_atlas_part_a.md:55` (963-Q09), `:65` (963-Q10).
- Simulation on `3300c09d` (worktree, removed): R1 bounds only -> `2 failed, 502 passed`
  (`test_egr_dilution_overlaps_are_reported`, `test_collision_audit_no_unresolved_overlaps`); R1 + collision keys
  1.19 / 0.5 -> `5 failed, 499 passed` (adds T-AUD-804 r4a, r4d, c1f). Collision audit new pairs: IGNITION/RICH,
  EGR_STUCK_OPEN/RICH, COOLANT_LEAK_INTERNAL/RICH.
- era1_002 is a case-library misfire (MF-001), lambda 1.112, hc 950 (T-AUD-670/804 sidecars).

### Rulings and the tradeoff that lost ###
- R2 lambda gate to 1.19 only with hc > 1000. Lost: open for every reading (era1_002 and R4(d) become RICH_MISFIRE).
- R3 masking keeps IGNITION at co <= 2.6; above goes to RICH. Lost: RICH wins 0.5-2.6 (same cylinder, no gas separator).
- Split 2026-12-16: GDI carbon 988, worn rings 989, cam overlap 990.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `504 passed, 1 skipped, 4 deselected`; R1+R2-open simulation `5 failed, 499 passed`; after count DEFERRED to the plan |
| step 3 | DEFERRED | no `T-AUD-974` marker on base |
| step 4 | DEFERRED | after commits |

### Exclusivity ###
gas_lab_ontology.yaml, rule_engine.py, gaslab tests. No parallel row touches gaslab.

### Progress hook ###
T-AUD-974: IGNITION_MISFIRE and RICH_MISFIRE at their 963-Q09/Q10 bounds, overlap decided by masking/collision.

### Cold read ###
skipped, plan-gated: Plan REQUIRED.

### Correction history ###
- 2026-12-16 plan approved with correction 1: S1 upheld (gate_exposed set); S2 ordered (bound-matching filter for RICH_MISFIRE at lambda >= 1.0 without hc > 1000). Opus 5.5 plan review (first run timed out at 30 min, re-run medium) RETHINK: filter must sit in _matching_fault_candidates so ranking.py sees it; folded in. Pre-existing ranking.py gap registered as T-AUD-991. Lost: leave S2 to T-AUD-987.

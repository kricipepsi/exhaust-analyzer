# Sidecar: T-AUD-971 (Cowork, 2026-12-16)

### Verified context ###
- RICH_MIXTURE `gas_lab_ontology.yaml:111-120` hc 0-300, co2 0-13.0, lambda 0.5-0.97; LEAN_MIXTURE `:123-132` co 0-0.1.
- Wiki `05_fault_atlas_part_a.md:44` (963-Q08) RICH HC to 500 at CO 3-5 %, λ < 0.97; `:49` (963-Q06) LEAN CO ≤ 0.5 %.
- Mass balance (gas_balance.py burn, hc 150): λ 0.93 CO 2.55 / CO2 13.63; 0.95 1.81/14.13; 0.96 1.44/14.37; 0.97 1.08/14.62.
- Simulation of R1 on `c872fd37` (worktree `recheck/scratch/wt971`): `3 failed, 464 passed`:
  `test_rule_engine::test_dna_gate_suppresses_gdi_fault` (RICH wins hc 500), `test_rule_engine_reachability::
  test_all_chemical_signature_values_reachable` and `test_validators::test_chemical_signature_30_values_emit`
  (O2_SENSOR_BIASED_LOW unreachable without trim). Base `467 passed, 1 skipped, 4 deselected`.
- New uncovered pairs and midpoint winners: `recheck/scratch/fam971/overlap_winners_971.py`.
- R4 probe: lean co 0.35/0.45 at co2 13.2-13.4 -> EXHAUST_AIR_LEAK on both DNA (simulated).

### Rulings and the tradeoff that lost ###
- R2 RICH wins hc 300-500 over VR/GDI. Lost: specific fault wins (names a part without evidence).
- R3 trim-gated reachability probe. Lost: DEFERRED_UNREACHABLE (hides a reachable value).
- R4 undiluted lean with co ≤ 0.45 is LEAN. Lost: leave EXHAUST_AIR_LEAK winning (makes the P5 widening dead above co 0.3).
- co2 max 14.6 kept from the ledger (λ 0.97 balance 14.62). Lost: the wiki's "< 14 %" at λ < 0.955 (the box keeps λ max 0.97).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `467 passed, 1 skipped, 4 deselected`; R1-only simulation `3 failed, 464 passed`; after count DEFERRED to the plan |
| step 3 | DEFERRED | no `T-AUD-971` marker on base |
| step 4 | DEFERRED | after commits |

### Exclusivity ###
gas_lab_ontology.yaml, rule_engine.py, gaslab tests. No parallel row touches gaslab.

### Progress hook ###
T-AUD-971: RICH_MIXTURE and LEAN_MIXTURE at their 963-Q08/Q06 bounds.

### Cold read ###
skipped, plan-gated: Plan REQUIRED.

### Correction history ###
- 2026-12-16 plan approved with correction 1 (Opus 5.5 high plan review RETHINK: the R4 guard would turn non-idle leak readings UNCLASSIFIED; fix = engine-state check, case e). Soft S1 (m = 4) and S2 (case b2) accepted: both were authoring errors. Lost: return for a second plan round.
- 2026-12-16 result correction 2 (Opus 5.5 medium result review REVISE, confirmed): R4 guard lacked the sum_valid_max bound, so no-trim external-O2 readings went LEAN with EXTERNAL_O2_SUSPECT. Fix + case f. Cowork ruling gap, not an implementer deviation. Lost: accept and register a follow-up row.

# Sidecar: T-AUD-988 (Cowork, 2026-12-16)

### Verified context ###
- GDI_INTAKE_VALVE_CARBON `gas_lab_ontology.yaml:330-346`; `clears_at_2500_rpm` has no reader (grep of gaslab/*.py).
- Wiki `06a_fault_atlas_oil_mechanical.md:44-45` (963-Q11).
- Simulation on `d2635015` (worktree): R1 alone -> `1 failed, 541 passed` (`test_ontology::test_t_aud_560_gdi_carbon_rich`).
- GDI-DNA grid (`recheck/scratch/fam971/gdi988_grid.py`, 448 valid readings): 290 move to GDI carbon
  (UNCLASSIFIED 201, POA 63, INCOMPLETE_OXIDATION 26); 17 leave it.

### Rulings and the tradeoff that lost ###
- R2 misfire band gated on a clearing 2500 reading. Lost: no gate (290-reading capture); a numeric clearing threshold (no source).
- Clearing = 2500 lambda in the NORMAL_OPERATION band and HC, O2 below idle (no new number).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW test file absent on base |
| step 2 | SIMULATED | base `542 passed, 1 skipped, 4 deselected`; R1-only simulation `1 failed, 541 passed`; after count DEFERRED to the plan |
| step 3 | DEFERRED | no `T-AUD-988` marker on base |
| step 4 | DEFERRED | after commits |

### Exclusivity ###
gas_lab_ontology.yaml, rule_engine.py or resolution.py, gaslab tests. No parallel row.

### Progress hook ###
T-AUD-988: GDI_INTAKE_VALVE_CARBON at its 963-Q11 bounds; misfire band needs a clearing 2500 RPM reading.

### Cold read ###
skipped, plan-gated: Plan REQUIRED.

### Correction history ###
- 2026-12-16 plan approved with correction 1: S1 (hc 310) upheld; N1 invalid reading_high is not clearing (case g). Opus 5.5 medium plan review PROCEED. Lost: promotion rule over LEAN_MIXTURE (rank is T-AUD-987).
- 2026-12-16 result correction 2: implementer record 02 (MW-009 oil fixture captured by the closed-loop band) upheld; closed-loop band excluded, misfire band + clearing high idle only. Cowork R2 gap. Lost: keep the closed-loop band.

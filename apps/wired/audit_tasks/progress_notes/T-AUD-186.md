# T-AUD-186 — remove 10 unread COMLab OBD mirror fields + the era key (inline, Cowork; re-tiered 2 -> 1)

Branch `fix/T-AUD-186` from `fix/T-AUD-185`. Ruling T-AUD-183 (remove, ADR-0003).

## Rulings
- Re-tier 2 -> 1, inline: the rehearsal (`C:/4DApp/recheck/T-AUD-186/rehearse.py` + the golden
  `test_t_aud_4p_fields_have_readers.py`) pins every edit; a lane run would reproduce a known patch. Codex second
  review kept (code row). Lost: lane dispatch (about 20 min, no new information).
- R1 `ingestion.py` OBDLiveDataPayload: delete total_trim_correction_delta_b2, lambda_perception_delta,
  per_cylinder_misfire_counts, ltft_cell_vector, w_theo, sensor_error_delta, manifold_vacuum_kpa, ve_pct,
  ve_validity, o2_failure_mode with their comments, and the docstring bullet; the unused O2FailureMode/VEValidity
  imports go. `lambda_perception_delta` of PerceptionContradictionResult / PowerLossResult / the response is a
  different, live field and stays.
- R2 `composition.py`: the 10 mapping lines + comments; the two unused imports.
- R3 `lab_pipeline_aggregator.py`: `sanitized["era_lambda_tolerance"]` and its comment (perception_contradiction
  takes the tolerance as an argument).
- R4 tests: test_ve_evidence_gate.py (only tested ve_pct) deleted; fuzz case wrong_o2_enum deleted (the field is
  gone; wrong_sample_enum / wrong_routing_enum still fuzz enums); test_trim_bounds_j1979 drops the 3 kwargs and the
  2 imports it took from ingestion; test_fault_atlas_router drops the manifold_vacuum_kpa kwarg and assert;
  test_t_aud_4p reworked: the 10 fields are absent from the model, its docstring and composition; fuel_system_status
  stays. Other tests that still pass the removed kwargs are unaffected (pydantic ignores extra fields) and stay.
- Producers unaffected: OBDLab keeps producing them (no model_config: extra ignored).
- Docs naming the fields: new row T-AUD-190.

## VERIFICATION GATE
- ruff on the 7 edited files: All checks passed!
- comlab (tests registry) 933 passed, 5 skipped (before 935: -1 fuzz case, -1 VE test); wired 193; ui 79.
- v7 corpus vs recheck/T-AUD-148/before.json: changed 0 of 314, family accuracy 223 of 314 (before 223), gained 0 lost 0.

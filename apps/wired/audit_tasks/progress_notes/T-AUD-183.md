# T-AUD-183 — unread COMLab input fields: survey and ruling (inline, Cowork, tier 1: comments only)

Branch `fix/T-AUD-183` from `fix/T-AUD-182`.

## Survey (grep of each field over comlab core/analytics, registry shim/schema/rules, apps/wired/wired, apps/ui)
- fuel_system_status: READ by v2 — integration_shim._open_loop (:403, used :430 on obd_live_data, T-COMA-13).
  The T-AUD-150 comment "no reader" was wrong for it; fixed.
- No v2 reader (composition.py only sets them): total_trim_correction_delta_b2, per_cylinder_misfire_counts,
  ltft_cell_vector, w_theo, sensor_error_delta, manifold_vacuum_kpa (UI also writes it, ui_payload.py:1120),
  ve_pct, ve_validity, o2_failure_mode; also the OBD input lambda_perception_delta (perception_contradiction
  computes its own; the shim maps the perception result) and sanitized["era_lambda_tolerance"]
  (aggregator.py:486; perception_contradiction takes the value as an argument).
- SessionMetadata.air_metering_strategy: unread (VinDNA's copy is read by the ERR-CONTRACT-002 validator).
- New: ECUHardwareChecker has no production caller since T-AUD-167 (83ed7f3e, `git log -S`), so
  per_bank_trim_delta, intake_air_temp_c, throttle_pos_pct reach only that dead module and its test.
- No model_config on the payloads: pydantic ignores extra fields, so removing a mirror field does not reject a
  producer payload.

## Ruling
Remove, not wire (ADR-0003: every field needs a named, existing consumer). No v2 rule asks for these signals;
wiring each is new rule design with no failing case. git keeps the code for a later v2 reader.
Lost: wire into v2 now. Split strictly into T-AUD-186 (10 OBD fields + era key), T-AUD-187 (DNA
air_metering_strategy), T-AUD-188 (ECUHardwareChecker + its 3 fields), T-AUD-189 (UI vacuum write).

## Change in this row (comments only)
ingestion.py docstring and field comments, composition.py and lab_pipeline_aggregator.py comments now name the
real reader or the removal row; the v1 fuse names (ECU-FUSE, BANK-FUSE, ECU-HW) are gone from code comments.

## VERIFICATION GATE
- ruff clean; comlab 376, wired 193 (test_t_aud_4p passes: every name still in the docstring), ui 79.

## Time
Branch reflog: cut 14:43:03; commit time is in the git log.

## Correction 1 (Codex gpt-6.2-sol, APPROVE WITH CORRECTIONS, `recheck/codex/T-AUD-183_review.md`)
All upheld: M1 "no caller" -> "no production caller" (its test calls it); L1 docstring: _resolve_single_source drops trims when _open_loop reports open loop; L2 "off by default" suffixes -> "v1 flag, deleted". ruff clean; comlab and wired pass.

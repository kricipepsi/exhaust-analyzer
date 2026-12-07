# T-AUD-189 — UI MAP input with no reader (inline, Cowork; tier 1)

Branch `fix/T-AUD-189` from `fix/T-AUD-188`.

## Survey
- The UI live-data "MAP (kPa)" box (key obd_map) wrote `obd["manifold_vacuum_kpa"]` into OBDLab's raw inputs.
  OBDLab reads it only in ve_engine (ve_pct, ve_validity, map_status), maf_linearity and the translator's w_theo /
  sensor_error_delta accumulator. After T-AUD-186 COMLab reads none of these and the UI shows none; the semantic
  gates, trim gate, rpm bucket and lambda that COMLab reads do not use it (rg manifold_vacuum_kpa obdlab/core: 3 files).
  So the box changed no verdict and no display.
- The freeze-frame "MAP (kPa)" box (ff_map -> ff_manifold_pressure_kpa) is a different, live input; it stays.

## Ruling
Remove the write and the box (ADR-0003 signal/noise: an input that changes nothing is noise to the user).
Lost: keep it for a future vacuum-leak rule (no rule asks for it; git keeps the code). UI-visible, reaches the
public app only through the operator's merge.

## Change
app.py: the gated MAP box, its None default, its widget-dict entry, the OBD_MAP_MIN/MAX import. ui_payload.py: the
constants, the FIELD_HELP entry, the payload write. test_ui.py: the FIELD_HELP asserts; NEW
test_map_input_is_not_sent (MAP sensor on + a value -> no manifold_vacuum_kpa; fails on the old ui_payload with the
AssertionError). 4DLab_UI_FieldMap.md row marked removed.

## VERIFICATION GATE
- ruff clean (3 files); ui 80 passed (79 + 1 new); AppTest run of app.py: 0 exceptions, the only MAP box left is
  the freeze-frame one.

## Correction 1 (Codex gpt-6.2-sol: APPROVE WITH CORRECTIONS, `recheck/codex/T-AUD-189_review.md`)
- L1 upheld: the new test used `payload.get("obd", {})`, which passes if the OBD section is dropped; it now asserts
  `payload["obd"]["engine_rpm"] == 850` and checks `payload["obd"]`. ui 80 passed; ruff clean.

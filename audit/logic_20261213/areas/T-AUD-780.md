# Logic Audit — T-AUD-780 (Streamlit UI `apps/ui/app.py`)

- **Row:** `T-AUD-780`
- **Tip SHA:** `a0528b07` (`git rev-parse --short=8 HEAD`; row base `f361b40d`, read there;
  `git diff --stat f361b40d HEAD -- apps/ui/app.py` is empty. Cowork pinned P1 on `b2f3636c`; the count matches,
  1 file, 1106 lines.)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-780 --list`

Reference only, not in scope: `apps/ui/ui_payload.py` (T-AUD-677), `apps/ui/4DLab_UI_FieldMap.md`,
`labs/comlab/comlab/schemas/response.py`, `labs/comlab/wiki/09_calibration_confidence.md`.

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `apps/ui/app.py` | 1106 | The Streamlit form: which module panels and fields render (module boxes, VIN decode confidence, PID $13 basic-mode gates, hardware overrides), the widget types, bounds and defaults, the `widgets` dict passed to `validate_widgets` and `build_diagnose_payload`, the Mode $06 repeating rows, and the verdict panel (abort banner versus severity banner, confidence band, abstain copy, sibling cards, echo table). | B1 (widgets -> `raw_inputs`), B7 (verdict render) |

## Leads

- **L1:** `CONFIRMED (D1)`. The GASLab High Idle grid (`apps/ui/app.py:497-508`) renders 5 fields; FieldMap §6 lists
  6, with Measured λ -> `high_idle_lambda`. `GAS_WIDGET_KEYS` (`apps/ui/app.py:297`) still keeps `gas_lambda_high`,
  which no widget creates. Severity LOW: no later stage reads a high-idle λ (CHARTER `## Trace deviations`:
  `_run_gaslab` never reads `gas_inputs["lambda_2500"]`; GASLab recomputes `high_idle_lambda`). The CoC targets part
  is `REJECTED`: FieldMap §2 says the CoC targets (`co_low_idle`, `co_high_idle`, `target_lambda_v112`,
  `stress_idle_rpm_target`) "are **not inputs**"; they feed the `?` guide only, so no widget is due.
- **L2:** `CONFIRMED (D2, D3)`. Names and types agree: every key that `build_diagnose_payload` reads by literal is in
  the `widgets` dict (`apps/ui/app.py:785-912`) and the reverse (key diff script, 0 missing either way). Integer
  widgets (`step=1`, int bounds) feed the `int(...)` fields (`hc`, `nox`, `engine_rpm`, FF `engine_rpm`,
  `vehicle_speed_kmh`, `run_time_since_start_sec`); every number widget defaults to `None`, so untouched fields are
  omitted. The C9 counters leave `app.py` as `int`; the `float(...)` cast is in `ui_payload.py` (T-AUD-677). Two
  gates drift: the Advanced expander gate (`gas_module or obd_module`, `apps/ui/app.py:691`) against the payload's
  `obd_module` gate (D2), and the C4 `downstream_o2_v` widget against the `downstream_o2_present` gate (D3). The
  triage radios default to `Always` and `Running` (`apps/ui/app.py:466-467`), so a DNA run with no symptom still
  sends `triage`; on 4 gas payloads (normal, rich, lean, misfire) this changed no verdict or score, so it is not
  recorded as a defect.

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 4 | `apps/ui/app.py:508` | LOW | `audit/logic_20261213/probes/T-AUD-780/D1.py` | Observed: the High Idle grid has 5 widgets and no measured-λ widget, and `GAS_WIDGET_KEYS` (`:297`) keeps state for a `gas_lambda_high` key that no widget creates. Expected: 6 fields with Measured λ (FieldMap §6), or no dead key. No consumer reads a high-idle λ (CHARTER `## Trace deviations`), hence LOW. |
| D2 | 6 | `apps/ui/app.py:691` | MEDIUM | `audit/logic_20261213/probes/T-AUD-780/D2.py` | Observed: with GASLab ticked and OBDLab unticked, the Advanced expander renders the OBD-channel fields (C2 trims, C3, C5, C6, C9 counters and readiness); a typed `stft_idle_pct=15.0` is dropped, because `build_diagnose_payload` sends them only under `obd_module`. The reverse (OBDLab only) drops `pre_post_cat_*`. The run proceeds with no notice. Expected: a field renders only when its channel is sent (FieldMap §1.2, "ticked = the channel is sent to the engine"). |
| D3 | 7 | `apps/ui/app.py:751` | MEDIUM | `audit/logic_20261213/probes/T-AUD-780/D3.py` | Observed: in basic mode with no downstream sensor ticked, the gated `obd_o2_dn` widget is hidden, but the C4 `downstream_o2_v` widget still renders and the payload carries `obd.downstream_o2_v=0.7`. With both widgets shown, the C4 value is written after the gated one and overwrites it (`ui_payload.py` advanced loop). Expected: downstream O₂ only when `downstream_o2_present` (FieldMap §1.6 and §12). The verdict did not change on the OBD lean payload tried (LC-001, 0.95 with and without). |
| D4 | 7 | `apps/ui/app.py:683` | MEDIUM | `audit/logic_20261213/probes/T-AUD-780/D4.py` | Observed: rows `[MID_01_TID_01 -20.0, MID_21_TID_01 30.0]`, delete row #1: the rows become `[MID_01_TID_01 -20.0]`. The widget keys `mon_id_{i}`/`mon_margin_{i}` (`:661`, `:678`) follow the list index, so after `pop(i)` the kept row is read back from the deleted row's widget state and written over the kept row. Expected: `[MID_21_TID_01 30.0]` (the button deletes its own row). With a full freeze frame, either row gave CF-004 0.8, so no verdict change was shown. |
| D5 | 4 | `apps/ui/app.py:434` | HIGH | `audit/logic_20261213/probes/T-AUD-780/D5.py` | Observed: with the DNA / VIN box unticked, the Primary Symptom expander (tier 1, tier 2, occurs during, engine state) is not rendered, so a no-DNA run cannot carry a symptom. Expected: tier 1 "always" visible (FieldMap §4.4) and triage kept regardless of `dna_module` (CHARTER B1). A symptom changes the verdict: rough idle / constant shudder lifts MF-001 from 0.901 to 1.0 on a rich gas payload, and won't start / prolonged crank gives NS-NO-RULE (abstained, `no_rule`) in place of MF-001. The payload side is T-AUD-677 D1 (`ui_payload.py:1060`). |
| D6 | 1 | `apps/ui/app.py:628` | MEDIUM | `audit/logic_20261213/probes/T-AUD-780/D6.py` | Observed: with PID $13 B1S1 ticked (upstream sensor fitted, no downstream) and the extended freeze frame open, the "Upstream O₂ B1S1 (V)" widget is hidden, because it is gated on `active_downstream_o2_present`. Expected: gated on the upstream sensor; the code's own help calls it the upstream sensor (`ui_payload.py` `FIELD_HELP["ff_o2_voltage_b1s1"]`, `:517`) and PID $13 help says sensor 1 is before the catalyst (`:812-813`). FieldMap §2 and §12 state the downstream gate, so the spec and the help text disagree. Verdict impact not tried. |

## Out-of-scope leads

- `apps/ui/ui_payload.py:1060`: `triage` is built only under `dna_module`, the payload half of D5 (T-AUD-677 D1). Owner T-AUD-677.
- `apps/ui/ui_payload.py:1251`: the C9 counters, which `app.py` sends as `int`, are cast with `float(val)` (CHARTER B1, "NOT ENFORCED"). Owner T-AUD-677.
- `apps/ui/ui_payload.py:1358`: the freeze-frame `o2_voltage_b1s1` drop on `active_downstream_o2_present`, the payload half of D6 (T-AUD-677 D4). Owner T-AUD-677.
- `apps/ui/4DLab_UI_FieldMap.md` §2 and §12: the spec gates FF `o2_voltage_b1s1` on `downstream_o2_present` (see D6). A spec change is its own decision. Owner Cowork.

# T-AUD-677: logic audit area, the UI payload builder

Row `T-AUD-677`, tip `261c3ff7` (read at BASE `5ac76c43`; `git diff --stat 5ac76c43 261c3ff7 -- apps/ui apps/wired` is empty), scope command
`C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-677 --list` (1 file, 1468 lines).
Reference only, not in scope: `apps/ui/app.py` (T-AUD-780), `apps/wired/wired/composition.py::validate_triage`,
`apps/wired/v7/load_corpus.py::row_to_raw_inputs`, `labs/comlab/comlab/config/symptom_prior.yaml`.

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `apps/ui/ui_payload.py` | 1468 | Widget dict -> `raw_inputs` for `wired.diagnose` (`build_diagnose_payload`): VIN default, triage mapping and the symptom-prior tag, basic/full-mode overrides, gas/OBD/DTC/freeze-frame inclusion and unit casts (AFR->λ, km->miles). Also decides the pre-run field issues (`validate_widgets`), the PID $13 and readiness derivations, the sibling pick (`distinct_family_siblings`) and the banner, notice and horizon copy. | B1 (S1 widgets -> `raw_inputs`), B7 (`distinct_family_siblings`, `severity_banner`, `horizon_meaning`, `basic_mode_notice`) |

## Leads

- L1: CONFIRMED (D1). `apps/ui/ui_payload.py:1060` builds `triage` only under `if widgets.get("dna_module"):`, so a direct call with a selected symptom and `dna_module=False` sends no triage (CHARTER B1). Through the UI this cannot be reached: `apps/ui/app.py:434` hides the symptom expander behind the same flag. Basic mode (a PARTIAL or NONE decode with `dna_module` ticked) keeps triage, so the lead's "basic runs" part is REJECTED. Hence MEDIUM.
- L2: CONFIRMED (D2). `apps/ui/ui_payload.py:1251` casts every C2..C9 passthrough with `float()`, and `:1255` sends `float(round(km / KM_PER_MILE))`. The 5 counters therefore arrive as `float` (CHARTER B1 expects `int`). CHARTER `## Trace deviations` records that OBDLab's `_raw_obd_value` turns whole floats back into `int` at S5, so no verdict moves: MEDIUM.
- L3: CONFIRMED (D3). `apps/ui/ui_payload.py:1015` returns `"running_rough"` for every (`rough_idle_shudder`, `constant_vibration_shudder`) pair. The v7 corpus tags that pair on only 57 of 307 rows; 250 are blank. `symptom_prior.yaml` measures its misfire purity on the tagged rows and treats a blank tag as neutral. On `era1_005` the tag lifts MF-001 from 0.951 to 1.0 and MF-002 from 0.950 to 1.0, a tie with the winner LC-001 (1.0). The comment at `:1085` ("as the v7 corpus tags these pairs") is false for 250 of 307 rows.

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 4 | `apps/ui/ui_payload.py:1060` | MEDIUM | `audit/logic_20261213/probes/T-AUD-677/D1.py` | Observed: a selected symptom (tier 1, tier 2, occurs, engine state) with `dna_module=False` gives `raw_inputs` with no `triage`. Expected: triage is kept whenever a symptom is selected (CHARTER B1, "NOT ENFORCED"), as `composition._symptom_without_vin` can resolve it without a VIN. Reachable only by a direct call, because `app.py:434` hides the widgets. |
| D2 | 5 | `apps/ui/ui_payload.py:1251` | MEDIUM | `audit/logic_20261213/probes/T-AUD-677/D2.py` | Observed: `stored_dtc_count`, `pending_dtc_count`, `permanent_dtc_count` and `warmup_cycles_since_clear` (`:1251`) and `miles_since_clear` (`:1255`, `737.0` for 1186 km) are emitted as `float`. Expected: `int` (CHARTER B1). OBDLab coerces whole floats back at S5, so no verdict changes. A non-whole direct-call value (for example 2.5) passes as-is. |
| D3 | 6 | `apps/ui/ui_payload.py:1015` | HIGH | `audit/logic_20261213/probes/T-AUD-677/D3.py` | Observed: the UI always sets `csv_primary_symptom="running_rough"` for (`rough_idle_shudder`, `constant_vibration_shudder`). On `era1_005`, MF-001 rises 0.951 -> 1.0 and MF-002 0.950 -> 1.0, which ties the winner LC-001 at 1.0 and reorders the siblings. Expected: no tag unless the input carries the evidence the tag stands for. The corpus leaves the pair blank on 250/307 rows, and `symptom_prior.yaml` (header, `running_rough` provenance) applies its 90 %-purity prior only to tagged rows, with blank rows at a 23 % misfire base rate. |
| D4 | 1 | `apps/ui/ui_payload.py:1358` | MEDIUM | `audit/logic_20261213/probes/T-AUD-677/D4.py` | Observed: freeze-frame `o2_voltage_b1s1` is dropped when `active_downstream_o2_present` is False, even though the upstream sensor is fitted. Expected: B1S1 is gated on the upstream sensor. The code's own text names it the upstream sensor: `FIELD_HELP` `:517`, and PID $13 help `:812-813` says sensor 1 is before the catalyst. The same wrong gate in `app.py:628` hides the widget. |
| D5 | 7 | `apps/ui/ui_payload.py:1242` | MEDIUM | `audit/logic_20261213/probes/T-AUD-677/D5.py` | Observed: the C2..C9 loop writes `obd["downstream_o2_v"]` from the ungated C4 widget after the gated basic write at `:1205-1208`. A car with no downstream sensor still sends 0.70, and when both widgets are typed the C4 value (0.70) silently replaces the basic one (0.20). Expected: absent with no downstream sensor, and no silent overwrite (the gate at `:1205`). |

## Out-of-scope leads

- `apps/ui/app.py:434`: the symptom expander renders only when `dna_module` is ticked, so a no-DNA run cannot carry a symptom (CHARTER B1). Owner T-AUD-780.
- `apps/ui/app.py:628`: the freeze-frame "Upstream O₂ B1S1" widget is gated on `active_downstream_o2_present` (same wrong gate as D4). Owner T-AUD-780.
- `apps/ui/app.py:751`: the C4 `downstream_o2_v` widget renders without the downstream-sensor gate that `app.py:561` applies to the basic one (feeds D5). Owner T-AUD-780.

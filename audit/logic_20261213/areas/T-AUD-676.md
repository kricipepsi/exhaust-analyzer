# T-AUD-676: logic audit, wired composition

- **Row:** `T-AUD-676`
- **Tip SHA:** `5b2f3e45` (`git rev-parse --short=8 HEAD`)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-676 --list` (4 files, 998 lines)
- **Charter:** `audit/logic_20261213/CHARTER.md` (stages S2..S6, boundaries B1..B6, defect classes 1-7)

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `apps/wired/wired/__init__.py` | 5 | Re-exports `diagnose` and `validate_triage` as the package API. | none |
| `apps/wired/wired/composition.py` | 871 | The whole S2..S7 seam: VIN/DNA decode or fallback, horizon, technician overrides, metadata, the S3 presence and range gates, the GASLab/OBDLab/DTCLab DNA views and payload mapping, and the COMLab request. | B2, B3, B4 (high-idle, gas-less non-starter), B5 (raw C2..C9 channels), B6 (DTC pass-through) |
| `apps/wired/wired/run_case.py` | 80 | CLI: loads one oil-case fixture, runs `diagnose`, prints code, confidence and degradation. | none (dev tool, no UI caller) |
| `apps/wired/wired/tracing.py` | 42 | Env-gated (`WIRED_OTEL`) OpenTelemetry span context manager; no-op when off or SDK absent. | none |

## Leads

- **L1:** `CONFIRMED (D1, D2)`. `_out_of_range_input` takes only `obd_inputs` (`apps/wired/wired/composition.py:225`, `:368-396`). A gas value outside the GASLab range raises `ValueError` from `GasReading` (D1: low or high idle). A negative `pre_post_cat_co_delta_pct` or a `lambda_measured` above 2.0 raises a pydantic `ValidationError` from `GasLabPayload`. A non-boolean C3/C9 flag raises a `ValidationError` from `OBDLiveDataPayload` (D2, `composition.py:668`, `:690`, `:704`). A blank `hc_high` raises `ValueError` from `int("")` (`composition.py:498-500` checks `is not None` only). Each of these should be a `FATAL_INCOMPLETE` abort (CHARTER B3, row "NOT ENFORCED").
- **L2:** `REJECTED`. `_build_gas_dna_view` does default to `2.0` / `4` (`apps/wired/wired/composition.py:583-584`). But `GasLabDnaView` requires both fields (`labs/gaslab/gaslab/dna_view.py:28-29`, `Field(...)`, so `None` cannot be sent), and no GASLab module reads either field. `grep -rn 'engine_displacement_liters\|cylinder_count' labs/gaslab/gaslab` finds only those two definitions. The defaults cannot change a GASLab output. The metadata path that COMLab reads already abstains at confidence `NONE` (`composition.py:461-470`, B2).
- **L3:** `REJECTED`. `era3_014` decodes with `model_year=None`, so `_build_dtc_dna_view` returns `None` (`apps/wired/wired/composition.py:760`). This is the B2 invariant, and `DtcLabDnaView.model_year` is a required `int` (`labs/dtclab/dtclab/schemas/dna_view.py:93`). The only reader of the view in the sanitize path treats `None`, `NONE` and `PARTIAL` alike: each emits the gated tag (`labs/dtclab/dtclab/core/routing_tag_mapper.py:105-116`). `PARTIAL` adds only a log line, so the DTCLab output does not change. The `model_year=None` decode itself is an out-of-scope lead (below).

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 5 | `apps/wired/wired/composition.py:225` | MEDIUM | `audit/logic_20261213/probes/T-AUD-676/D1.py` | Observed: `build_diagnose_payload` with `gas_hc=25000` gives a payload, and `diagnose` raises `ValueError: gas_hc out of range: 25000` from `GasReading`. The same happens for co/co2/o2/nox and the high-idle set, a negative `pre_post_cat_co_delta_pct`, `lambda_measured > 2.0` (`ValidationError`), and a blank `hc_high` (`int("")`). Expected: a `FATAL_INCOMPLETE` abort from the S3 gate, as the OBD channels get (CHARTER B3, "NOT ENFORCED" row). MEDIUM: the Streamlit widgets bound the gas fields to the schema limits (`apps/ui/ui_payload.py:15-26`), so the live form cannot send them. |
| D2 | 5 | `apps/wired/wired/composition.py:668` | MEDIUM | `audit/logic_20261213/probes/T-AUD-676/D2.py` | Observed: `bidirectional_fuel_response_ok_bool="maybe"` (same for `readiness_supported_complete_bool` and `clear_counters_unsupported_bool`, lines 690 and 704) goes past S3 unchecked, and `diagnose` raises a pydantic `ValidationError` from `OBDLiveDataPayload`. Expected: an `OBD_INPUT_OUT_OF_RANGE` / `FATAL_INCOMPLETE` abort (CHARTER B3: the 3 boolean C3/C9 flags are type-checked before lab invocation). Reachable only by a direct call: `build_diagnose_payload` sends only `True`/`False`. |
| D3 | 4 | `apps/wired/wired/composition.py:192` | LOW | `audit/logic_20261213/probes/T-AUD-676/D3.py` | Observed: `_derive_horizon` is called 0 times over the decode, DNALab and fallback VIN paths. `VinDNA.resolved_horizon` is a dataclass field with a default (`labs/vinlab/vinlab/models.py:214`), so `to_json_payload` always holds the key, and `_build_fallback_vin_dna` sets it (`composition.py:802`). Expected: a reachable branch, or no branch. Dead code. The charter S2 row and `_derive_horizon`'s docstring describe it as the live horizon source, which misleads a reader about where B2's horizon comes from. |
| D4 | 4 | `apps/wired/wired/composition.py:211` | LOW | `audit/logic_20261213/probes/T-AUD-676/D4.py` | Observed: `overrides.number_of_banks` 1 vs 2 changes only `user_input_echo_audit` in the whole `diagnose` output. The write goes to `vin_dna["number_of_banks"]`, and its named consumer (`# consumer: GASLab DNA view number_of_banks`, line 212) has no reader in GASLab (`labs/gaslab/gaslab/dna_view.py:30` is the only hit). The S3 bank-2 gate and OBDLab read `obd_inputs["number_of_banks"]` instead (`composition.py:406`). Expected: the override reaches a consumer, as its comment and CHARTER B2 claim. On the UI path both values come from one widget, so no verdict changes. |

## Out-of-scope leads

- `labs/vinlab/vinlab/decoder.py:725`: a VIN with an undecoded model year (`WDD1770441J098476`, case `era3_014`, a post-2010 Mercedes) gets `HORIZON_LEGACY`, and wired passes the key through unchanged. This is the CHARTER B2 "NOT ENFORCED" silent downgrade. Owning row: T-AUD-678.
- `labs/gaslab/gaslab/rule_engine.py:179`: the wideband calibration matches any `upstream_o2_type` that contains "wideband", so the UI override `WIDEBAND_NB_SIM` (a wideband sensor with narrowband output) gets the GAS_WIKI §7.14/§7.15 wideband bounds. Whether NB-sim belongs there needs a domain source. Owning row: T-AUD-673.

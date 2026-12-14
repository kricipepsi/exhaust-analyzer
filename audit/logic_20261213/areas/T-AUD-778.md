# Logic Audit — T-AUD-778 (COMLab ingestion and response schemas)

- **Row:** `T-AUD-778`
- **Tip SHA:** `f361b40d` (`git rev-parse --short=8 HEAD`; row base `00648c3c`, read there; the two commits between
  them are T-AUD-775's and change no in-scope file: `git diff --stat 00648c3c HEAD -- labs/comlab/comlab/schemas` is
  empty. Cowork pinned P1/P2 on `b2f3636c`; the counts match.)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-778 --list`

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `labs/comlab/comlab/schemas/__init__.py` | 82 | Re-exports the 35 public names of `vocabulary` as the `comlab.schemas` namespace. No logic. | none |
| `labs/comlab/comlab/schemas/ingestion.py` | 581 | The inbound contract `OrchestratorInboundRequest`: Pydantic bounds and types of the GASLab, OBDLab and DTCLab mirrors, the C2..C9 raw channels, the era validator (`SessionMetadata._known_horizon`), the DTC regex gate, the ERR-CONTRACT-002/003 VIN consistency gates, the `vehicle_dna` -> `metadata` derivation and the gas-required-unless-`will_not_start` gate. | B4, B5, B6 |
| `labs/comlab/comlab/schemas/response.py` | 142 | The outbound contract `OrchestratorFinalUIOutput`: the literal sets for horizon, degradation, confidence, VIN confidence, severity and the 16 fault families; `confidence_score` in `[0, 1]`, at most 5 siblings, 1..8 remediation steps, 140/280-char text caps. | B7 |
| `labs/comlab/comlab/schemas/vocabulary.py` | 674 | The cross-lab `StrEnum` wire values (horizon, buckets, chemical signatures, sample validity, trim gate, fuel-system status, DTC tags, Mode $06 states, verdict enums), the `DTC_REGEX` constant, the `RpmStateBucket`/`Mode06MonitorState` aliases and the frozen `LabRoutingDirective`. | B4, B5, B6, B7 |

## Leads

- **L1:** `REJECTED` — on the `diagnose()` path the C2..C9 floats never reach the schema raw: `_raw_obd_value`
  range-checks them and returns `int(number)` for the five counters, and rejects a fractional value
  (`apps/wired/wired/composition.py:351-353`). On a direct call the `int | None` counters
  (`labs/comlab/comlab/schemas/ingestion.py:426`) take a whole float in Pydantic lax mode (`13.0` -> `13`) and reject
  `13.5` (`ValidationError`). Every other C2..C9 channel is typed `float` with bounds that contain the composition range
  (`ingestion.py:376-438` against `composition.py:111-144`), so no UI value is coerced or rejected wrongly. Adjacent
  finding, not a float: the same counters take a `bool` (`True` -> `1`), which is D5.
- **L2:** `REJECTED` — every COMLab enum equals its producer's member set: `ChemicalSignature` (35),
  `SampleValidity` (4) against `gaslab.contracts`; `EngineStateBucket` (5), `TrimAnalyticsGate` (9),
  `FuelSystemStatus` (4) against `obdlab.schemas.vocabulary`; `DTCRoutingTag` (17), `HistoricalFaultContext` (4),
  `Mode06MonitorState` (4), `FuelSystemStatus` against `dtclab.schemas.vocabulary`; `DownstreamTrimRole` (3) against
  `vinlab.models`. The six response literals equal their vocabulary enums (`labs/comlab/comlab/schemas/response.py:25-51`),
  and the mirror `FreezeFrameRecord` has the same fields and bounds as DTCLab's. On the composition path the request
  is built with `metadata` and the explicit `downstream_trim_role`/`has_catalyst` (`composition.py:241-251`), so the
  optionality agrees. The drift is on the alternative `vehicle_dna` input of the same schema, which composition does not
  use: D1, D2, D3 (`labs/comlab/comlab/schemas/ingestion.py:558`). The free-`str` `chemical_state` (D6) accepts more
  than the enum but rejects nothing a producer emits.

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 5 | `labs/comlab/comlab/schemas/ingestion.py:558` | MEDIUM | `audit/logic_20261213/probes/T-AUD-778/D1.py` | A request sent with `vehicle_dna` gets a `SessionMetadata` with `fuel_delivery_type=None` when `vin_dna.fuel_delivery_type=GDI`; expected `GDI`, as the `metadata` producer sends it (`composition.py::_build_metadata`, consumer `integration_shim._hardware_gate`, which then prunes a GDI-only rule on a non-MODERN era). Direct call only. |
| D2 | 3 | `labs/comlab/comlab/schemas/ingestion.py:565` | MEDIUM | `audit/logic_20261213/probes/T-AUD-778/D2.py` | The `vehicle_dna` derivation copies `engine_displacement_liters` for a `confidence=NONE` decode (`2.0`), while the line below drops `cylinder_count_decoded` for the same decode; expected `None` (T-AUD-393 rule in `composition.py::_build_metadata`: a NONE decode's litres are invented), else `integration_shim._resolve_derived` computes `maf_per_litre` from an unknown displacement. Direct call only. |
| D3 | 5 | `labs/comlab/comlab/schemas/ingestion.py:571` | MEDIUM | `audit/logic_20261213/probes/T-AUD-778/D3.py` | The `vehicle_dna` derivation takes `has_catalyst` from `vin_dna.emissions` but not `downstream_trim_role`, so `SECONDARY_FUEL_TRIM` becomes the default `NONE`; expected the emissions value, as `composition.py:247` reads it for the `metadata` path (consumer `perception_contradiction` O2-health qualification, `perception_contradiction.py:167,240`). Direct call only. |
| D4 | 5 | `labs/comlab/comlab/schemas/ingestion.py:320` | MEDIUM | `audit/logic_20261213/probes/T-AUD-778/D4.py` | `_validate_dtc_list` uses `re.match` with a `$`-anchored `DTC_REGEX`, so `"P0300\n"` passes (`$` matches before a final newline); expected `ValidationError` per CHARTER B6 (`^[BCPU][0-3][0-9A-F]{3}$`), as the Pydantic `pattern` on `Mode06MonitorResult.monitor_id` rejects the same trailing newline. The accepted code does not equal `"P0300"` for any downstream lookup. Direct call only. |
| D5 | 5 | `labs/comlab/comlab/schemas/ingestion.py:426` | MEDIUM | `audit/logic_20261213/probes/T-AUD-778/D5.py` | The five C9 counters (`stored/pending/permanent_dtc_count`, `warmup_cycles_since_clear`, `miles_since_clear`, lines 426-436) take `True` as `1` (Pydantic lax `int`); expected rejection, as the producer gate `composition.py::_parse_bounded_number` refuses a bool ("is not a number") and CHARTER B1 calls them whole-number counts. Direct call only. |
| D6 | 5 | `labs/comlab/comlab/schemas/ingestion.py:181` | MEDIUM | `audit/logic_20261213/probes/T-AUD-778/D6.py` | `GasLabPayload.chemical_state` is a free `str`: a misspelt label (`LEAN_MIXTUER`) validates; expected `ValidationError`, since the class docstring (line 176) defines it as the canonical `ChemicalSignature` label. The registry then drops the unknown label to `chemistry_state=None` without an error (`registry/integration_shim.py:621-624`), so a typo becomes "no chemistry evidence". Direct call only. |
| D7 | 4 | `labs/comlab/comlab/schemas/ingestion.py:375` | LOW | `audit/logic_20261213/probes/T-AUD-778/D7.py` | `OBDLiveDataPayload.freeze_frame_pids` (`FreezeFramePIDs`) has no reader in `labs/comlab` outside the schema, though `FreezeFramePIDs.o2_voltage`/`o2_downstream` name consumers SF-001..009 and SF-006 (lines 220, 223); those rules read `ff.o2_voltage_b1s1` and `obd.downstream_o2_v` (`registry/integration_shim.py:361,364`). Dead mirror with misleading consumer comments; its `0.0`/`0` defaults (lines 215, 217) would be fabricated values if a reader were added. |
| D8 | 5 | `labs/comlab/comlab/schemas/ingestion.py:176` | LOW | `audit/logic_20261213/probes/T-AUD-778/D8.py` | The `GasLabPayload` docstring calls `chemical_state` the 34-value label; `ChemicalSignature` has 35 members (its own docstring, `vocabulary.py`, says 35). Comment contradicts the code. |
| D9 | 5 | `labs/comlab/comlab/schemas/ingestion.py:236` | LOW | `audit/logic_20261213/probes/T-AUD-778/D9.py` | The `FreezeFrameRecord` docstring says 6 derived symptom flags; the model has 7 `ff_*` fields (CHARTER B6 says 7). Comment contradicts the code. |
| D10 | 5 | `labs/comlab/comlab/schemas/vocabulary.py:414` | LOW | `audit/logic_20261213/probes/T-AUD-778/D10.py` | The `RpmStateBucket` alias comment says `EngineStateBucket` has "same 4 members"; it has 5 (`OFF_TEST_POINT` added by T-AUD-197; class docstring says five). Comment contradicts the code. |
| D11 | 5 | `labs/comlab/comlab/schemas/vocabulary.py:439` | LOW | `audit/logic_20261213/probes/T-AUD-778/D11.py` | The `DTCRoutingTag` docstring calls it "this 19-value enum ... aligned with DTCLab"; it has 17 members, equal to DTCLab's 17 (the 19-value set is the registry's, T-AUD-775 lead). Comment contradicts the code. |
| D12 | 5 | `labs/comlab/comlab/schemas/ingestion.py:331` | LOW | `audit/logic_20261213/probes/T-AUD-778/D12.py` | The `OBDLiveDataPayload` docstring says raw STFT/LTFT are replaced by `total_trim_correction_delta`; the model mirrors `shrtft1`, `longft1`, `shrtft2`, `longft2` (lines 349-360) and the registry reads them. Comment contradicts the code. |

## Out-of-scope leads

- `labs/comlab/registry/schema_v2.py:127` — the registry `DTCRoutingTag` has `GPF_HISTORY` and `UNKNOWN_FORMAT`
  (line 132), which neither DTCLab nor COMLab's `DTCRoutingTag` (17 members) can emit, so a rule keyed on them cannot
  fire from a real payload; owning row T-AUD-775.

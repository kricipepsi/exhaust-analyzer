# T-AUD-678: logic audit, VINLab, DNALab and SymptomLab

- **Row:** `T-AUD-678`
- **Tip SHA:** `261c3ff7` (`git rev-parse --short=8 HEAD`)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-678 --list` (14 files, 1863 lines)
- **Charter:** `audit/logic_20261213/CHARTER.md` (stage S2, boundary B2, defect classes 1-7)

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `labs/dnalab/dnalab/__init__.py` | 13 | Re-exports `build_vehicle_dna` and `VehicleDNA`. | none |
| `labs/dnalab/dnalab/assembly.py` | 48 | Refuses a triage dict without all five keys (`SymptomValidationError`), then decodes the VIN and resolves the symptom into one `VehicleDNA`. | B2 (S2 DNALab path of `composition._diagnose`) |
| `labs/symptomlab/symptomlab/__init__.py` | 60 | `resolve()`: one cached `SymptomValidator` per catalog path; returns a `SymptomDNA`. | B2 (`symptom_dna`) |
| `labs/symptomlab/symptomlab/validator.py` | 103 | Loads the 21 allowed (tier_1, tier_2) pairs; refuses an unknown pair or an unknown `occurs_during` / `engine_state` / `load_state` member. | B2 (`symptom_dna`), B4 (`engine_state`) |
| `labs/vinlab/vinlab/__init__.py` | 40 | `decode()`: one cached `RobustVINDecoder` per data dir. | B2 |
| `labs/vinlab/vinlab/db/__init__.py` | 3 | Package marker. | none |
| `labs/vinlab/vinlab/db/tecdoc_query.py` | 100 | `lookup_engine_ref`: exact, then normalised (alphanumeric, upper) engine-code match in `vref.db`; `open_vref_readonly` has no caller. | B2 (tech-mask source) |
| `labs/vinlab/vinlab/decoder.py` | 915 | The whole decode: charset and checksum bypasses, WMI, model year (passthrough and Mercedes type-code rules give `None`), H2 year bound for known years only, VDS engine row (weak-share drop), `vref.db` tech-mask and CoC inside the year window, cylinder fallback, air metering, horizon (euro, else year, else LEGACY), stress RPM, confidence flags. | B2 (every `vin_dna` field, `resolved_horizon`, `confidence`) |
| `labs/vinlab/vinlab/overlay/__init__.py` | 3 | Package marker. | none |
| `labs/vinlab/vinlab/overlay/air_metering.py` | 51 | (has_maf, has_map) -> `PrimaryLoadCalculation` and `AirMeteringStrategy`; neither sensor -> MAP-only. | B2 (`air_metering_strategy`, DTC view) |
| `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` | 418 | Last-resort cylinder count, configuration and induction from brand engine-code rules, else displacement bands. | B2 (`cylinder_count`, `number_of_banks`) |
| `labs/vinlab/vinlab/overlay/horizon.py` | 37 | Euro class -> horizon (raises on an unknown string); year -> horizon (1990-2000 LEGACY, 2001-2010 ADAPTIVE, else MODERN). | B2 (`resolved_horizon`) |
| `labs/vinlab/vinlab/overlay/stress_rpm.py` | 39 | Stress-idle RPM: noise-test RPM in [2800, 5000], else the UNECE R51 value from rated RPM, else 3750. | B2 (`stress_idle_rpm_target`) |
| `labs/vinlab/vinlab/overlay/switches.py` | 51 | Upstream O2 type: vref hint WB/NB wins; else year >= 2001 with GDI/port injection -> WIDEBAND_AFR; else NARROWBAND. | B2 (`emissions.upstream_o2_type`, S3 O2 key) |

## Leads

- **L1:** `CONFIRMED (D1)`. `WDD1770441J098476` (`era3_014`) gets `model_year=None` from the Mercedes type-code rule (`labs/vinlab/vinlab/decoder.py:907`), so the H2 year bound is skipped (`decoder.py:612`) and the 2018 car decodes in scope. Its engine row (`MERCEDES-BENZ 17704 -> 260.920`) has no `vref.db` row: flag `engine_not_in_vref`, so `confidence=PARTIAL` and `euro_emission_category=None`. With neither euro nor year, `decoder.py:725` sets `HORIZON_LEGACY` (D1). The `2.0` L is **not** a default: it is the map row's stated `engine_displacement` (share `1.000`), read at `decoder.py:304-307`; `_apply_vref_techmask` keeps it because no db row applies. `overlay/horizon.py` is not at fault: `_year_to_horizon` is not called with `None` (`decoder.py:725`). The horizon change alone does not move the verdict on `era3_014`: with the decoded DNA patched to `HORIZON_MODERN` or `HORIZON_ADAPTIVE`, both the UI-form and the corpus payload still give `NF-001`, `HIGH_ASSURANCE`, `FULL_FUSION` (scratch experiment `C:/4DApp/recheck/scratch/T-AUD-678/sev.py`), so D1 is MEDIUM.

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 6 | `labs/vinlab/vinlab/decoder.py:725` | MEDIUM | `audit/logic_20261213/probes/T-AUD-678/D1.py` | Observed: a VIN with no decoded model year and no known euro gets `resolved_horizon=HORIZON_LEGACY`; `WDD1770441J098476` (a 2018 W177) reaches `execution_meta.resolved_horizon` as LEGACY. All 402 digit-form Mercedes VDS rows built as `WDB<vds>01A123456` decode LEGACY the same way. Expected: no silent LEGACY for a modern VIN with `model_year=None` (CHARTER B2, `CHARTER.md:131`, "NOT ENFORCED"). The VINLab wiki states the LEGACY default (`labs/vinlab/wiki/10_decode_scope_rules.md:222`), so the fix row must settle wiki against charter. The verdict on `era3_014` does not change (Leads). |
| D2 | 3 | `labs/vinlab/vinlab/decoder.py:418` | MEDIUM | `audit/logic_20261213/probes/T-AUD-678/D2.py` | Observed: `downstream_o2_present=(model_year is not None and model_year >= 1996)` makes an unknown year mean "no downstream sensor". `VBANE5350ZA123456` (BMW N52B30, year code `Z`) decodes at `HIGH`, `EURO_4`, with `downstream_o2_present=False`; at HIGH the UI uses the decoded DNA (`apps/ui/app.py:382`) and hides the downstream O2 input (`app.py:561`), so that reading cannot be sent. Same at `decoder.py:459`. Expected: `True`, by the line's own rule (OBD-II, year >= 1996): the applied `vref.db` row has `my_start` 2005 and the car is Euro 4 (Euro 3 from 2001, wiki `10_decode_scope_rules.md` §10.8). 194 of the scanned year-`Z` VINs decode HIGH this way. Verdict effect not tried. |
| D3 | 3 | `labs/vinlab/vinlab/decoder.py:414` | MEDIUM | UNREPRODUCED | Observed: an unknown model year is passed to `derive_upstream_o2_type` as `2000` (also `decoder.py:456`), so the year rule (`overlay/switches.py:103`, year >= 2001 -> WIDEBAND_AFR) can never fire for it; `era3_014` (a 2018 car, no vref hint) gets `NARROWBAND`. On a direct `diagnose` call this picks the S3 O2 key: patched to `WIDEBAND_AFR`, the `era3_014` corpus payload aborts `OBD_INPUT_INCOMPLETE`. On the UI path PARTIAL is basic mode and the UI override masks it; every HIGH year-unknown VIN in the scan had a vref `o2_type` hint. Expected: the sensor type for an unknown year — domain value needs a source. |
| D4 | 6 | `labs/vinlab/vinlab/decoder.py:906` | MEDIUM | `audit/logic_20261213/probes/T-AUD-678/D4.py` | Observed: a passthrough year code returns `(None, None)` with no confidence flag, so `VBANE5350ZA123456` decodes `confidence=HIGH` with `model_year=None`. Wired then drops the DTCLab DNA view (`apps/wired/wired/composition.py:760`), and DTCLab treats `None` as confidence NONE and skips its strict HIGH gates (`labs/dtclab/dtclab/core/routing_tag_mapper.py:105-106`), while COMLab and the UI see HIGH. Expected: one consistent `vin_confidence` per VIN (CHARTER B2, `CHARTER.md:130-131`): either the unknown year downgrades the decode, or DTCLab keeps the view. Verdict effect not tried. |
| D5 | 5 | `labs/vinlab/vinlab/decoder.py:409` | LOW | `audit/logic_20261213/probes/T-AUD-678/D5.py` | Observed: an unknown euro gives `euro_emission_category=None` (also the `None` start value at `decoder.py:692`). Expected per the wiki: "`euro_emission_category` stays `EURO_1`" (`labs/vinlab/wiki/10_decode_scope_rules.md:213-214`, "the contract enum has no unknown value"); but `VinDNA.euro_emission_category` is `EuroEmissionCategory | None` (`labs/vinlab/vinlab/models.py:213`) and wired maps `None` to `"UNKNOWN"` (`composition.py:586`, `:766-772`). The wiki sentence is stale against code and model; `None` does not invent a Euro 1 car. The probe is neutral on which side moves. |

## Out-of-scope leads

- `apps/wired/wired/composition.py:760`: `_build_dtc_dna_view` returns `None` for `model_year=None` even when the decode is `HIGH` (D4), which bypasses DTCLab's strict HIGH gates for that VIN. Owning row: T-AUD-676.
- `labs/vinlab/vinlab/models.py:169`: `Emissions.downstream_o2_present` is a plain `bool` with default `False`, so "unknown" has no representation (the root of D2's choice). Owning row: T-AUD-779.

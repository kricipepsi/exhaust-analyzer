# OBDLab edge-case census at 8f9e66cf (2026-12-26)
Paths: `O/` = `labs/obdlab/obdlab/`, `C/` = `labs/comlab/`, `W` = `apps/wired/wired/composition.py`. Probe names: `ob_selfcheck.py <tree> <case>` (O*),
`ob_extra.py <tree>` (X*). Baseline outputs: `sc_base.txt`, `x_base.txt`.

## A. Open ledger rows and audit topics (22)
| # | Source | Where the wrong value is decided | Symptom -> harm | Probe |
|---|---|---|---|---|
| 1 | T-AUD-1172 | `O/core/semantic_consistency_checker.py:104` | warm OL -> raw exception | O4a, O4b, X4e, X4f |
| 2 | T-AUD-1173 | `W:237` (no handler), `O/core/pid_ingestion_validator.py:_check_dna_rpm` | 8000 rpm in full mode -> exception | O4d |
| 3 | T-AUD-1174 | `C/comlab/core/perception_contradiction.py:217,233` | legacy car, normal .65/.8/.2 V -> SF-001/002 .95 | O8f, O8g, O8h |
| 4 | T-AUD-1175 | `C/registry/rules/no_fault.json` row `obd_lambda` | healthy car at .1-.4/.6-.9 V loses NF-001 | O8a, O8c, O8d, O8i, X2 |
| 5 | T-AUD-1176 | `O/core/o2_normalizer.py:133-147` | 0.0 V green; .95 V SF-001 | O6a-O6d, X2 |
| 6 | T-AUD-1177 | `O/core/analytics_preconditions.py:17-28` | rear-sensor code drops the front trims, silent | O1b, O1c, O1d, O2a, O2b |
| 7 | T-AUD-1178 | `C/comlab/core/lab_pipeline_aggregator.py:354` | -40 C: since T-AUD-1171 not green, but the coolant circuit is not named | O7a, O7b |
| 8 | T-AUD-1179 | `C/registry/rules/rich_mixture.json`, `catalyst_failure.json` | bank 2 trims unread outside LC-001 | O10a-O10g |
| 9 | T-AUD-1180 | same rules; `lean_condition.json` | the STFT/LTFT split decides the family | O9a-O9e, X3 |
| 10 | T-AUD-1181 | `apps/ui/ui_payload.py:1384` | cleared codes, incomplete monitors -> NF-001 | O11a, O11b |
| 11 | T-AUD-1182 | `C/registry/integration_shim.py:_resolve_derived` | live MAF unread | O13a-O13e |
| 12 | T-AUD-1183 | `O/schemas/vocabulary.py` FuelSystemStatus | CL_FAULT -> exception; state missing in the form | X4a |
| 13 | T-AUD-1184 | `W:_run_obdlab` | rpm 0 on a running engine accepted | O12a, O12b |
| 14 | T-AUD-1185 | `O/core/ve_engine.py`, `maf_linearity.py`, gates 1, 4-8 | dead code | `corpus_fields.py`, consumer grep (REPORT G1) |
| 15 | T-AUD-1238 | `apps/ui/ui_payload.py` ROUTING_NOTICES | blocked trims: the text does not say why | O1e, O3a |
| 16 | O17 (in 1180) | `O/core/sensor_signal_translator.py:171` | frozen total trim is 0.0 for a real trim | no reader on the default path: UNPROVEN harm |
| 17 | O18 | `integration_shim.py:_trims_contradict_health` | total +14 % -> NF-001 | X3 7/7; correct value NEEDS SOURCE: UNPROVEN |
| 18 | O19 | `analytics_preconditions.py:31-34` | P0335/P0340 block the trims | O1f; correct value NEEDS SOURCE: UNPROVEN |
| 19 | O24 | `O/core/state_bucketing.py` | 800 rpm OFF_TEST_POINT on HIGH cars | only reader DeltaEngine, off by default: UNPROVEN harm |
| 20 | T-AUD-1274 | `apps/wired/v7/load_corpus.py:293` | corpus: narrowband 0.0 mapped to .70 V | corpus defect, not a car input: UNPROVEN |
| 21 | new, found while tracing 1173 | `W:226` | coolant 200 C (outside the OBDLab bounds, not in `_out_of_range_input`) -> exception; the form cannot send it | X4d |
| 22 | new, found while tracing 1173 | `W:471-480` | narrowband car with a leftover wideband value is refused | X4c |

## B. T-AUD markers in the OBDLab code (25 distinct, 62 lines). Each is a past patch.
| # | Marker | Special case it added | Now |
|---|---|---|---|
| 23 | 17 | AirMeteringStrategyError | dead (VE) -> G1 |
| 24 | 96 | VE skew cutoff | dead -> G1 |
| 25 | 610 | lb/min conversion factor | dead (no sender of alternate units) -> G1 |
| 26 | 692 | inHg gauge vacuum to MAP; wideband pre-check in W | dead -> G1; copy in W -> G4 |
| 27 | 707 | VE formula placement | dead -> G1 |
| 28 | 838 | VE classifier arguments | dead -> G1 |
| 29 | 840 | no IAT, no VE | dead -> G1 |
| 30 | 846 | zero theoretical air flow abstains | dead -> G1 |
| 31 | 112 | None/overflow in unit conversions | dead -> G1 (the finite check stays) |
| 32 | 113 | bool/inf in misfire counts and LTFT cells | dead -> G1 (the bank-count check stays) |
| 33 | 674 | D9 canonical None, D10 cells, D12 commanded lambda, D14 | dead -> G1 (D3, D10 rpm, D13 stay) |
| 34 | 706 | WOT 90 %, VE 200 % cap, sentinels (UNSOURCED-EDGE) | dead -> G1 (rpm headroom 1.05 stays) |
| 35 | 104 | stoich zone edge .60 V | dissolved -> G2 (no zone table) |
| 36 | 812 (with 931, 933 in W) | PID range 0-1.275 V, copied into W twice | one owner -> G4 |
| 37 | 689 | O2 code list copied from the DTCLab history tag | corrected -> G5 |
| 38 | 24a | railed trim limits | general bound: keep |
| 39 | 107 | non-finite volts | general input check: keep |
| 40 | 109 | non-finite, bool in a bound field | general input check: keep |
| 41 | 114 | bank count 1 or 2 | general input check: keep |
| 42 | 569, 912 | bank trims mirrored to COMLab | contract note: keep |
| 43 | 770 | 75 C in a comment | note: keep |
| 44 | 836 | absent voltage stays None | correct unknown state: keep |
| 45 | 841 | absent ECT is cold | correct unknown state: keep |
| 46 | 845 | required PIDs | correct refusal: keep |

Census total **46**: 22 topics + 24 marker lines (25 markers; 569 and 912 are one contract note).
A marker has no harm probe of its own. For 23-34 the proof is the G1 reachability check (no sender or no reader, 0 of 586 verdicts move).

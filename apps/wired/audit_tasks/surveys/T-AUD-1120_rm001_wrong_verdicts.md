# T-AUD-1120: RM-001, SF-001, and EL-001 wrong-verdict survey

Branch `agy/T-AUD-1120`, base `826d2f40`.
P1 reproduced at `apps/wired/audit_tasks/PROGRESS.md:46` (`T-AUD-1120`, `pending`, dep `T-AUD-1118` `done` at `apps/wired/audit_tasks/PROGRESS_ERA12.md:33`).
Format follows `C:/4DApp/recheck/scratch/survey_T-AUD-1111.md` (the task cites `surveys/survey_T-AUD-1111.md`, which is not in the clone).
All probes ran inline with `C:/4DApp/.venv/Scripts/python.exe -` and `PYTHONPATH` inside `C:/4DApp/.agy/T-AUD-1120` (`registry.__file__` and `wired.composition.__file__` resolved under `C:/4DApp/.agy/T-AUD-1120`).
No probe file was written outside the worktree.

**Source status.** All 23 cases cited in this report carry `NO LOCAL SOURCE`:
- 20 cases cite `cases/cases_petrol_master_v5.csv`. That file is absent (`pathlib.Path(".").rglob("*master_v5*")` returns `[]`).
- 3 cases (`era2_005`, `era2_015`, `era2_019`) cite `cases_petrol_era_v1.csv`. That file is absent (`pathlib.Path(".").rglob("*era_v1*")` returns `[]`).
- Even where `provenance_flags_json` says `"observed"` (`era2_005`, `era2_015`, `era2_019`), no source file exists in the clone.
- Embedded `library_conclusion` and `viability_note` strings come from `apps/wired/v7/data/cases_petrol_v7.csv` only.

## Q1

Baseline command over `C:/4DApp/recheck/scratch/sim1116/run/*.json`:
`C:/4DApp/.venv/Scripts/python.exe -c "import json,pathlib; from collections import Counter; s={}; [s.update(json.loads(p.read_text())) for p in sorted(pathlib.Path('C:/4DApp/recheck/scratch/sim1116/run').glob('*.json'))]; c=Counter(v['base'][0] for v in s.values() if v['base'][2]!=v['exp'][0]); print(len(s),sum(c.values()),c.most_common(6))"`
Output: `314` cases, `250` family hits, `64` wrong verdicts (`RM-001`: `11`, `MF-001`: `6`, `SF-001`: `5`, `EL-001`: `4`).

Re-run command at `826d2f40` over `apps/wired/v7/data/cases_petrol_v7.csv`:
inline Python running `wired.composition.diagnose(v7.load_corpus.row_to_raw_inputs(row))` on all `314` rows with `PYTHONPATH` set to the worktree folders.
Output: `247` hits and `67` wrong verdicts. `RM-001` stays `11` wrong verdicts (none moved from `sim1116/run`).
`RM-001` (`labs/comlab/registry/rules/rich_mixture.json:6-56`) has `base_weight: 0.9` and zero `GATING` rows.
Its evidence rows are `RICH_MIXTURE` (`DEFINITIVE`), `longft1 le -10.0` (`SUGGESTIVE`), `shrtft1 le -10.0` (`SUGGESTIVE`), and `["P0172","P0175"]` (`SUGGESTIVE`).
In `labs/comlab/registry/integration_shim.py:1410-1411`, `_speaks_alone` lets `RM-001` fire on one `SUGGESTIVE` row when `_rich_side(obs)` is true (`lambda_chem < 0.98`).
In `labs/comlab/registry/integration_shim.py:1365-1379`, C2 `TRUE_RICH` (`stft_idle_pct + ltft_idle_pct <= -15.0`) calls `_override_boost` (`integration_shim.py:1113-1128`), which uses `base_weight` (`0.9`) when `_score_rule_raw` returns `None`.

Table of all 11 wrong `RM-001` cases (`apps/wired/v7/data/cases_petrol_v7.csv`, line numbers from `csv.DictReader` starting at 2):

| Case (CSV line) | Label (`tag`, `excl`) | `RM-001` score and firing rows | Competing / expected rule | What the source says (`NO LOCAL SOURCE`) |
|---|---|---|---|---|
| `CASE-039` (`L87`) | `ecu_fault/EF-003` (`viable`, `false`) | `0.95` via `_speaks_alone` (`rich=True`, `lam_chem=0.9211`): `shrtft1 le -10.0 [-10.0] (S)` | `EF-003` did not fire (`raw=None`); `RM-002` `0.80`, `IF-003` `0.57` | `cases_petrol_v7.csv:87`: `"Hybrid exits EV mode; ICE cold restart; enrichment strategy did not exit; ECT=65°C too high for enrichment to continue; hung in open loop"`. `lib=Hybrid_Cold_Restart_Enrichment_Hang`. Synthetic. |
| `ECU-009` (`L147`) | `ecu_fault/EF-003` (`viable`, `false`) | `1.00`: `RICH_MIXTURE (D)`, `lam_chem=0.9369`, `stft=0`, `ltft=0`, `o2v=1.0` | `EF-003` `0.85` (`dlam=0.0631`, `longft1/shrtft1 in_range`); `SF-002` `0.95`, `RM-004` `0.90`, `SF-008` `0.86`, `RM-002` `0.80` | `cases_petrol_v7.csv:147`: `"Rich gas; STFT=0 = open loop"`. `lib=ECU_Corrupted_Adaptive_Open_Loop`. Synthetic. |
| `EXP-N017` (`L164`) | `lean_condition/ERR-LC-001` (`viable`, `true`) | `0.95` via `_speaks_alone` (`rich=True`, `lam_chem=0.9743`): `shrtft1 le -10.0 [-12.0] (S)` | `MW-005` `0.80` (`INCOMPLETE_COMBUSTION`, `hc=220`). `P0299` stored | `cases_petrol_v7.csv:164`: `"Torn bypass diaphragm; air recirculates; rich at boost; idle ok"`. Excluded by `T-AUD-585` (idle slot contradicts note). Synthetic. |
| `EXP-N020` (`L167`) | `sensor_fault/SF-005` (`viable`, `false`) | `1.00`: `RICH_MIXTURE (D)`, `longft1 le -10.0 [-18.0] (S)`, `shrtft1 le -10.0 [-20.0] (S)` | `SF-008` `0.96` (C6 `MAF_UNDERREAD`), `SF-001/002` `0.95` (C6), `RM-004` `0.95`, `EF-002` `0.80`, `SF-005` `0.75` (C6, `raw=None`) | `cases_petrol_v7.csv:167`: `"Vehicle at altitude; BARO calc stuck SL; over-fuelling; trims maxed neg"`. `lib=BARO_Calculation_Stuck_Sea_Level`. Synthetic. |
| `EXT-216` (`L192`) | `no_fault/NF-001` (`viable`, `true`) | `1.00`: `longft1 le -10.0 [-25.0] (S)`, `shrtft1 le -10.0 [-25.0] (S)`, `P0172 (S)` | `MF-003` `0.90`, `RM-006` `0.90`, `SF-008` `0.86`, `EF-002` `0.85`, `NF-001` did not fire | `cases_petrol_v7.csv:192`: `"Cold start at ECT=45°C; open-loop enrichment"`. Excluded by `T-AUD-400` (`P0172`, `CL`, `lam=0.82` contradict `no_fault`). Synthetic. |
| `EXT-219` (`L195`) | `sensor_fault/SF-004` (`viable`, `false`) | `1.00`: `RICH_MIXTURE (D)`, `longft1 le -10.0 [-15.0] (S)`, `shrtft1 le -10.0 [-20.0] (S)`, `P0172 (S)` | `SF-004` `0.77` (`P0172`); `RM-004` `0.95`, `MF-003` `0.90`, `SF-008` `0.86`, `EF-002` `0.85` | `cases_petrol_v7.csv:195`: `"MAF over-reporting (7.2 g/s at hot idle vs expected 3.5). ECU adds excess fuel; gas confirms rich (λ=0.91)"`. `lib=MAF_Overreport_Faulty_Sensor_Element`. Synthetic. |
| `PDF-4G-02` (`L224`) | `misfire/MF-003` (`viable`, `false`) | `1.00`: `RICH_MIXTURE (D)`, `lam_chem=0.9474`, `stft=0`, `ltft=0`, `o2v=0.0` | `MF-003` did not fire (`raw=None`); `RM-004` `0.90`, `RM-002` `0.80` | `cases_petrol_v7.csv:224`: `"Rich + misfire warm idle; calc λ=0.920"`. `lib=High_CO_HC_Regular_Misfire`. Synthetic. |
| `YAML-CSV100` (`L247`) | `invalid_input/` (`invalid`, `true`) | `1.00`: `RICH_MIXTURE (D)`, `lam_chem=0.7501`, `P0172 (S)` | `RM-004` `0.90`, `MF-003` `0.85`, `SF-004` `0.77`; expected `fatal_incomplete`, got `FULL_FUSION` | `cases_petrol_v7.csv:247`: `"Severe_Intake_Restriction"` (`hc=400, co=8.0, co2=8.0, lam=0.7`). Synthetic. |
| `era2_005` (`L25`) | `sensor_fault/SF-007` (`viable`, `false`) | `1.00`: `longft1 le -10.0 [-12.0] (S)`, `shrtft1 le -10.0 [-15.0] (S)`; `lam_chem=0.9922` (`rich=False`) | `SF-007` did not fire (`P0135` passes, `o2_voltage le 0.2 (G)` fails); `RM-005` `0.90`, `SF-008` `0.86`, `EF-002` `0.80` | `cases_petrol_v7.csv:25`: `"Heated Oxygen Sensor (HO2S) Internal Heater Burnout"`. `lib=Lazy_O2_Sensor_Aging`. `cases_petrol_era_v1.csv` absent (`NO LOCAL SOURCE`). |
| `era2_015` (`L34`) | `lean_condition/ERR-LC-001` (`viable`, `true`) | `0.95` via `_speaks_alone` (`rich=True`, `lam_chem=0.9743`): `shrtft1 le -10.0 [-12.0] (S)` | `MW-005` `0.80` (`INCOMPLETE_COMBUSTION`, `hc=220`). `P0299` stored | `cases_petrol_v7.csv:34`: `"Split Turbocharged Intercooler Boot/Hose"`. Excluded by `T-AUD-585` (idle copies `EXP-N017`, 2500 reads lean `1.15`). `cases_petrol_era_v1.csv` absent (`NO LOCAL SOURCE`). |
| `era2_019` (`L37`) | `mechanical_wear/MW-008` (`viable`, `false`) | `1.00` via C2 `TRUE_RICH` override (`raw=None`, `stft_idle+ltft_idle=-16.6 <= -15.0`; `lam_chem=1.0109`) | `MF-001` `0.951` (`hc=250`, `P0300`), `MF-003` `0.90`, `MW-008` did not fire (`raw=None`) | `cases_petrol_v7.csv:37`: `"Defective PCV Diaphragm Drawing Raw Intake Oil"`. `cases_petrol_era_v1.csv` absent (`NO LOCAL SOURCE`). |

## Q2

**Comparison between `sim1116/run`, `c5930e09`, and `826d2f40`.**
The `agy` lane forbids `git checkout c5930e09`, so the probe ran at `826d2f40`.
Command: `git diff --stat c5930e09..826d2f40 -- labs/ apps/wired/v7/ apps/ui/`
The only non-test code diffs are `apps/ui/ui_payload.py` (UI form check, not used by `diagnose`) and `labs/comlab/registry/rules/cam_timing.json` (`P0010`–`P0025`).
Command: inline Python check over all 23 cases for `P0010`–`P0025` in `dtc_confirmed_json`, `dtc_pending_json`, and `obd_active_dtcs_json`.
Output: `[]` (zero overlap). Therefore the `826d2f40` verdicts match `c5930e09` for all 23 cases.

**Which cases moved from `sim1116/run`.**
Across all `314` rows, `20` verdicts moved between `sim1116/run` and `826d2f40`.
- `RM-001`: `0` moved (stays `11` wrong).
- `EL-001`: `0` moved (stays `4` wrong).
- `SF-001`: **`3` new wrong verdicts** (`5` in `sim1116/run` to `8` at `826d2f40`), all former `NF-001` `0.93` cases exposed when `T-AUD-1130` removed the C9 `base_weight` bypass:
  - `CSV-128`: `NF-001 0.93` → `SF-001 0.95` (excluded by `T-AUD-1261`).
  - `PDF-HI-005`: `NF-001 0.93` → `SF-001 0.95` (`excl=false`).
  - `PDF-HI-010`: `NF-001 0.93` → `SF-001 0.95` (`excl=false`).

**Cause of 7 of 8 `SF-001` cases.**
In `apps/wired/v7/load_corpus.py:293-305`, the loader treats `obd_pid_oxygen_sensor_volts` as a wideband lambda ratio even for `NARROWBAND_0_TO_1V`:
any value `< 0.99` (including `0.0`, an unset sentinel) becomes `0.70 V`.
`labs/obdlab/obdlab/core/o2_normalizer.py:43,152-154` maps `0.70 V` to `obd_lambda = 0.95`.
Count command: inline Python check over `cases_petrol_v7.csv` for `obd_pid_oxygen_sensor_volts in ("0","0.0")`.
Output: `19` of `314` rows carry `0`/`0.0`, including `5` of the `8` wrong `SF-001` cases (`PDF-4G-01`, `PDF-4G-05`, `RULE-NOx-1`, `PDF-HI-005`, `PDF-HI-010`).
Two more (`case_015`, `CSV-128`) carry `0.98`, which also maps to `0.70 V` (`0.95`).

`SF-001` (`labs/comlab/registry/rules/sensor_fault.json:6-49`) has `base_weight: 0.85`.
Its rows are `O2_SENSOR_BIASED_HIGH` (`DEFINITIVE`), `lambda_perception_delta lt -0.05` (`DEFINITIVE`), and `["P0131","P0132"]` `none_present` (`GATING`).
On `PDF-HI-005` (`hc=15, co=0.1, co2=15.2, o2=0.3, nox=30`), `load_corpus.py` injects `0.70 V` (`0.95`), yielding `dlam = -0.0604` and `SF-001 0.95`.

| Case (CSV line) | Label (`tag`, `excl`) | Moved vs `sim1116`? | `SF-001` score and firing rows | Competing / expected rule | What the source says (`NO LOCAL SOURCE`) |
|---|---|---|---|---|---|
| `EXP-N005` (`L152`) | `ecu_fault/EF-003` (`viable`, `false`) | no | `1.00`: `O2_SENSOR_BIASED_HIGH (D)`, `dlam lt -0.05 [-0.0775] (D)`, `o2v=1.0 -> 0.45 V -> obd_lam=1.00` | `SF-008` `0.86`, `EF-003` `0.85` (`dlam=-0.0775`, trims `0.0`) | `cases_petrol_v7.csv:152`: `"Frayed ground; alternator ripple mimics healthy O2 switching; truth lean"`. Synthetic. |
| `PDF-4G-01` (`L223`) | `catalyst_failure/CF-001` (`viable`, `false`) | no | `0.95`: `dlam lt -0.05 [-0.0679] (D)` (`o2v=0.0 -> 0.70 V -> 0.95`) | `CF-001` `0.901` (`nox=850`), `SF-008` `0.86`, `EF-003` `0.85` | `cases_petrol_v7.csv:223`: `"Pre-cat readings; NOx high before cat"`. Synthetic. |
| `PDF-4G-05` (`L227`) | `misfire/ERR-MF-005` (`viable`, `false`) | no | `0.95`: `dlam lt -0.05 [-0.0601] (D)` (`o2v=0.0 -> 0.70 V -> 0.95`) | `SF-008` `0.86`, `EF-003` `0.85`, `MW-002` `0.85` (`WORN_VALVE_SEALS`) | `cases_petrol_v7.csv:227`: `"Dead injector with catalyst lit; calc λ=0.997"`. Synthetic. |
| `RULE-NOx-1` (`L241`) | `invalid_input/` (`invalid`, `true`) | no | `0.95`: `dlam lt -0.05 [-0.1208] (D)` (`o2v=0.0 -> 0.70 V -> 0.95`) | `SF-008` `0.86`, `EF-003` `0.85`; expected `fatal_incomplete`, got `FULL_FUSION` | `cases_petrol_v7.csv:241`: `"Rule: NOx>300 at load AND λ>1.0 = lean/EGR fail"`. Synthetic. |
| `case_015` (`L301`) | `rich_mixture/ERR-RM-003` (`viable`, `true`) | no | `0.95`: `dlam lt -0.05 [-0.0819] (D)` (`o2v=0.98 -> 0.70 V -> 0.95`) | `SF-008` `0.86`, `EF-003` `0.85` | `cases_petrol_v7.csv:301`: `"Marginal lambda mismatch (Brett vs analyser ~0.07)"`. Excluded by `T-AUD-585`. Synthetic. |
| `CSV-128` (`L139`) | `no_fault/NF-001` (`viable`, `true`) | yes (`NF-001 0.93`) | `0.95`: `dlam lt -0.05 [-0.0551] (D)` (`o2v=0.98 -> 0.70 V -> 0.95`) | `SF-008` `0.86`, `CF-004` `0.80`, `NF-001` did not fire (`hc=220`) | `cases_petrol_v7.csv:139`: `"Cold-start: rich enrichment + retarded timing for fast cat light-off"`. Excluded by `T-AUD-1261`. Synthetic. |
| `PDF-HI-005` (`L230`) | `no_fault/NF-001` (`viable`, `false`) | yes (`NF-001 0.93`) | `0.95`: `dlam lt -0.05 [-0.0604] (D)` (`o2v=0.0 -> 0.70 V -> 0.95`) | `SF-008` `0.86`, `EF-003` `0.85`, `NF-001` failed (`dlam` / C9) | `cases_petrol_v7.csv:230`: `"High idle baseline; excellent combustion"`. Synthetic. |
| `PDF-HI-010` (`L234`) | `no_fault/NF-001` (`viable`, `false`) | yes (`NF-001 0.93`) | `0.95`: `dlam lt -0.05 [-0.0587] (D)` (`o2v=0.0 -> 0.70 V -> 0.95`) | `SF-008` `0.86`, `EF-003` `0.85`, `NF-001` failed (`dlam` / C9) | `cases_petrol_v7.csv:234`: `"Reference baseline at high idle"`. Synthetic. |

`EL-001` (`labs/comlab/registry/rules/exhaust_leak.json:6-43`) has `base_weight: 0.851` and zero `GATING` rows.
Its rows are `EXHAUST_AIR_LEAK` / `EXHAUST_AIR_LEAK_UPSTREAM` (`DEFINITIVE`), `longft1 ge 10.0` (`SUGGESTIVE`), and `["P0171","P0174"]` (`SUGGESTIVE`).
In `labs/comlab/registry/integration_shim.py:1410-1411`, `_speaks_alone` lets `EL-001` fire on one `SUGGESTIVE` row when `_rich_side(obs)` is true.

| Case (CSV line) | Label (`tag`, `excl`) | Moved vs `sim1116`? | `EL-001` score and firing rows | Competing / expected rule | What the source says (`NO LOCAL SOURCE`) |
|---|---|---|---|---|---|
| `CASE-041` (`L89`) | `invalid_input/` (`invalid`, `true`) | no | `0.951`: `EXHAUST_AIR_LEAK (D)` | `CF-003` `0.90`, `EL-002` `0.85`, `EL-003` `0.80`; expected `fatal_incomplete`, got `GAS_DOMINANT` | `cases_petrol_v7.csv:89`: `"Exhaust leak at probe tip dilutes sample with air; CO2+O2=16.0% appears ok but O2>>3% and CO2<10%; Lambda_Gas=1.8 physically impossible"`. Synthetic. |
| `EXP-N030` (`L176`) | `mechanical_wear/MW-003` (`viable`, `false`) | no | `0.951` via `_speaks_alone` (`rich=True`, `lam_chem=0.8535`): `longft1 ge 10.0 [25.0] (S)`, `P0171 (S)` | `SF-008` `0.86`, `EF-001` `0.851`, `RM-002` `0.80`, `IF-003` `0.57`, `MW-003` did not fire (`raw=None`) | `cases_petrol_v7.csv:176`: `"Coolant leak into exhaust poisons O2; reads lean; truth=rich + white smoke"`. Synthetic. |
| `YAML-PDF_HI_007` (`L272`) | `invalid_input/` (`invalid`, `true`) | no | `0.951`: `EXHAUST_AIR_LEAK (D)` | `EL-002` `0.85`, `EL-003` `0.80`; expected `fatal_incomplete`, got `GAS_DOMINANT` | `cases_petrol_v7.csv:272`: `"High Lambda with Low CO/HC (Exhaust Leak / False Air)"`. Synthetic. |
| `YAML-TC11` (`L279`) | `invalid_input/` (`invalid`, `true`) | no | `1.00`: `EXHAUST_AIR_LEAK (D)`, `P0171 (S)` | `LC-001` `0.90`, `MF-002` `0.85`, `EL-002` `0.85`, `EL-003` `0.80`, `VL-002` `0.75`; expected `fatal_incomplete`, got `FULL_FUSION` | `cases_petrol_v7.csv:279`: `"Mechanical Lean (80%)"`. Synthetic. |

## Q3

| Cause | Cases | Evidence of the wrong verdict | Ruling |
|---|---|---|---|
| `load_corpus.py` maps `0.0` sentinel and `0.98` to `0.70 V` (`obd_lambda=0.95`) | `PDF-4G-01`, `PDF-4G-05`, `RULE-NOx-1`, `PDF-HI-005`, `PDF-HI-010`, `case_015`, `CSV-128` (`7` of `8` `SF-001`) | `load_corpus.py:293-305` turns `0.0` (19 of 314 rows) and `0.98` into `0.70 V` (`obd_lambda=0.95`, `o2_normalizer.py:43`), creating `dlam < -0.05` on stoich/healthy gas | Proposed row 1 (distinct from `T-AUD-1134` bias direction) |
| Five `tag=invalid` cases bypass `fatal_incomplete` and run rules | `YAML-CSV100` (`RM-001`), `RULE-NOx-1` (`SF-001`), `CASE-041`, `YAML-PDF_HI_007`, `YAML-TC11` (`EL-001`) | All 5 have `expected_crash_abort=fatal_incomplete`, yet return `FULL_FUSION` or `GAS_DOMINANT` | Proposed row 2 (check runner / abort contract) |
| C2 `TRUE_RICH` override boosts `RM-001` from `raw=None` on non-rich gas | `era2_019` (`1` `RM-001`) | `integration_shim.py:1365-1379` boosts `base_weight 0.9` to `1.0` when `lam_chem=1.0109` (`rich=False`) and `MF-001` (`0.951`) holds `hc=250` and `P0300` | Proposed row 3 (mirror of `T-AUD-1130` for C2) |
| `RM-001` fires on negative trims alone without rich gas, beating `P0135` | `era2_005` (`1` `RM-001`) | `RM-001` has zero `GATING` rows and scores `1.0` on trims `-15/-12` with `lam_chem=0.9922`; `SF-007` fails `o2_voltage le 0.2 (G)` | Proposed row 4 |
| `RM-001` (`0.95–1.0`) outscores cause rules on rich gas (synthetic, no source) | `CASE-039`, `ECU-009`, `EXP-N020`, `EXT-219`, `PDF-4G-02` (`5` `RM-001`) | `RM-001` hits `0.95–1.0` while `EF-003` (`0.85`), `SF-004` (`0.80`), `SF-005` (`0.80`) hit lower ceilings and `MF-003` misses | Proposed row 5 (audit synthetic labels before ceiling change) |
| `EL-001` fires on rich gas via `_speaks_alone` (`EXP-N030`) | `EXP-N030` (`1` `EL-001`) | `EL-001` (`0.951`) beats `EF-001` (`0.851`), `SF-008` (`0.86`), and `RM-002` (`0.80`); `MW-003` misses `COOLANT_LEAK_INTERNAL` | Fold into `T-AUD-1136` (listed out of scope here) |
| Excluded synthetic contradictions (`accuracy_excluded=true`) | `EXT-216`, `EXP-N017`, `era2_015` (`3` `RM-001`) | Already excluded by `T-AUD-400` and `T-AUD-585`; no rule change needed | no row |
| Single synthetic `SF-001` case (`EXP-N005`) | `EXP-N005` (`1` `SF-001`) | `o2v=1.0 -> 0.45 V -> 1.00`, `lam_chem=1.0775`, `dlam=-0.0775`; `SF-001` (`1.00`) beats `EF-003` (`0.85`) | Fold into `T-AUD-1134` (listed out of scope here) |

Count check: `RM-001` = `1 + 1 + 1 + 5 + 3 = 11`. `SF-001` = `7 + 1 = 8` (`5` in `sim1116/run`, `3` new at `826d2f40`). `RULE-NOx-1` also appears in the invalid-case row. `EL-001` = `3 + 1 = 4`.

Proposed row:
- **Goal:** Stop `apps/wired/v7/load_corpus.py:293-305` from mapping `0.0` (and `0.98`) narrowband entries to `0.70 V` (`obd_lambda = 0.95`). Leave `obd_pid_oxygen_sensor_volts` unset when the CSV cell is `0.0` as an unpopulated placeholder. Document the column unit contract.
- **Pass line:** `PDF-HI-005` and `PDF-HI-010` stop triggering `SF-001` `0.95` via synthetic `0.70 V`. `PDF-4G-01` (`nox=850`) reports `CF-001` `0.901` instead of `SF-001` `0.95`. Check all 19 `0.0` rows in `cases_petrol_v7.csv` and pass `v7` tests without regressions on real narrowband voltage cases.
- **Files:** `apps/wired/v7/load_corpus.py`, `apps/wired/v7/data/cases_petrol_v7.csv` (only if `0.0` rows are blanked instead of sentinel-handled), `apps/wired/v7/tests/`.
- **Tier:** 2 (corpus loader unit-contract fix affecting 19 CSV rows, independent of `T-AUD-1134`).

Proposed row:
- **Goal:** Survey the 5 `tag=invalid` cases (`YAML-CSV100`, `RULE-NOx-1`, `CASE-041`, `YAML-PDF_HI_007`, `YAML-TC11`). They declare `expected_crash_abort=fatal_incomplete` but return `FULL_FUSION` or `GAS_DOMINANT`. Decide per case whether `diagnose()` must abort or the CSV expectation must change.
- **Pass line:** Each of the 5 cases returns `FATAL_INCOMPLETE` or receives a revised CSV expectation with a cited rule. None counts as an unexamined wrong `RM-001`/`SF-001`/`EL-001` verdict.
- **Files:** `apps/wired/v7/data/cases_petrol_v7.csv`, `labs/gaslab/` (only if a dilution/invalid-sample gate is missing), `apps/wired/v7/tests/`.
- **Tier:** 2 (cross-lab input contract vs CSV oracle check).

Proposed row:
- **Goal:** Require `_score_rule_raw(rule, obs) is not None` (or `_rich_side(obs)`) before C2 `TRUE_RICH` calls `_override_boost` for `RM-001`/`RM-003`/`RM-004` at `labs/comlab/registry/integration_shim.py:1376-1379`. This mirrors `T-AUD-1130`.
- **Pass line:** On `era2_019` (`lambda_chem=1.0109`, `hc=250`, `P0300`, `stft_idle_pct=-5.9`, `ltft_idle_pct=-10.7`), `RM-001` does not override `MF-001` (`0.951`) from `raw=None`. Check all 8 corpus rows with `stft_idle_pct + ltft_idle_pct <= -15.0` (`era2_019`, `CASE-023`, `CASE-040`, `PDF-HI-001`, `RULE-CO-1`, `YAML-PDF_HI_001`, `case_002`, `case_017`). Pass comlab tests.
- **Files:** `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/tests/`.
- **Tier:** 2 (shim override guard mirroring `T-AUD-1130`).

Proposed row:
- **Goal:** Prevent `RM-001` from firing at `1.00` on negative fuel trims alone when measured gas lies in `0.98–1.02` (`rich=False`). Also inspect `SF-007`'s `o2_voltage le 0.2 (G)` gate on `P0135` (`era2_005`).
- **Pass line:** On `era2_005` (`P0135`, `stft=-15`, `ltft=-12`, `lambda_chem=0.9922`), `RM-001` does not beat `P0135` sensor-fault evidence. Verify zero regressions on true rich-mixture cases in `cases_petrol_v7.csv` and pass comlab tests.
- **Files:** `labs/comlab/registry/rules/rich_mixture.json`, `labs/comlab/registry/rules/sensor_fault.json`, `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/tests/`.
- **Tier:** 2 (evidence gate tightening on `RM-001` and `SF-007` check).

Proposed row:
- **Goal:** Audit the 5 rich-gas cases where `RM-001` (`0.95–1.0`) outscores a cause rule (`CASE-039`/`EF-003`, `ECU-009`/`EF-003`, `EXP-N020`/`SF-005`, `EXT-219`/`SF-004`, `PDF-4G-02`/`MF-003`). Decide per case whether to adjust rule priority or `cases_petrol_v7.csv` before changing any `base_weight` or `confidence_ceiling`.
- **Pass line:** One table records whether each expected cause has measurable distinguishing inputs without external narrative (`NO LOCAL SOURCE`). Then file one fix row per supported rule (`EF-003`, `SF-004`, `SF-005`, `MF-003`) or mark unsupported rows `accuracy_excluded`.
- **Files:** `apps/wired/audit_tasks/surveys/` (survey output only), then `apps/wired/v7/data/cases_petrol_v7.csv` or the named rule JSON in follow-up rows.
- **Tier:** 2 (audit/precedence ruling before modifying `confidence_ceiling` values).

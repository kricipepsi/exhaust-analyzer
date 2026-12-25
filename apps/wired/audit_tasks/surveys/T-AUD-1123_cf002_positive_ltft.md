# T-AUD-1123: CF-002 positive LTFT survey

Branch `agy/T-AUD-1123`, base `5dc40b5f`.
P1 reproduced from `apps/wired/audit_tasks/PROGRESS.md:47` and `C:/4DApp/recheck/scratch/audit_20261224/REPORT.md:6,13,29`.
All probes ran inline via `C:/4DApp/.venv/Scripts/python.exe -` with `PYTHONPATH` pointing inside `C:/4DApp/.agy/T-AUD-1123` (`registry.__file__` and `registry.integration_shim.__file__` verified under `C:/4DApp/.agy/T-AUD-1123/labs/comlab/registry/`).
No throwaway files were written outside the worktree.

## Q1

`CF-002` lives in `labs/comlab/registry/rules/catalyst_failure.json:57-115`:

- `fault_family`: `"catalyst_failure"` (`catalyst_failure.json:63`)
- `competition_group`: `"catalyst_failure"` (`catalyst_failure.json:100`)
- `display_name`: `"Catalytic converter hiding an engine fault (fuel trims high)"` (`catalyst_failure.json:65`)
- `description`: `"Catalyst masking — cat cleans tailpipe to pristine levels (NORMAL_OPERATION chemistry) but elevated LTFT reveals upstream mechanical wear or oil burn the cat is compensating for; perception_flag: tailpipe is perception, OBD trims are the tell"` (`catalyst_failure.json:64`)
- `base_weight`: `0.701` (`catalyst_failure.json:99`)
- `confidence_ceiling`: `0.8` (`catalyst_failure.json:101`)
- `perception_flag`: `"perception_only"` (`catalyst_failure.json:102`)
- `passes_cases`: `["CSV-121", "CSV-122", "EXP-N008", "EXT-232", "EXT-233", "CASE-015"]` (`catalyst_failure.json:103-110`)
- `source_wiki_refs`: `["GAS_VOCABULARY §3", "OBD_VOCABULARY §2", "DTC_VOCABULARY §4"]` (`catalyst_failure.json:111-115`)

Evidence rows for `CF-002`:

| Group | Field / condition | Tier | `wiki_ref` | Line |
|---|---|---|---|---|
| `chemistry_evidence` | `state == "NORMAL_OPERATION"` | `DEFINITIVE` | `GAS_VOCABULARY §3` | `catalyst_failure.json:66-72` |
| `obd_evidence` | `longft1 ge 10.0 %` | `SUGGESTIVE` | `OBD_VOCABULARY §2` | `catalyst_failure.json:74-81` |
| `obd_evidence` | `hc le 35.0 ppm` | `SUGGESTIVE` | `GAS_VOCABULARY §2` | `catalyst_failure.json:82-89` |
| `dtc_evidence` | `["P0420", "P0430"]`, `any_match` | `SUGGESTIVE` | `DTC_VOCABULARY §4` | `catalyst_failure.json:91-98` |

`CF-002` has zero `GATING` rows.
Because `NORMAL_OPERATION` is `DEFINITIVE` (+0.10), not `GATING`, `CF-002` fires whenever `longft1 >= 10.0` or `hc <= 35.0` or a catalyst DTC matches (34 of 293 viable corpus cases; command in Q4).
The rule also carries a sign reversal from v1: `labs/comlab/registry/docs/REGISTRY_AUDIT.md:101` lists v1 `ERR-CF-005` as `NORMAL_OPERATION | GAS_ONLY | 0.75 | longft1 ≤ -10.0`.
In the shim, `labs/comlab/registry/integration_shim.py:1163-1179` disqualifies `NF-001` whenever `abs(longft1) >= 10.0`.
At `labs/comlab/registry/integration_shim.py:1380`, `CF-002` is excluded from the C2 failed-catalyst index prune (`if rule.rule_id in ["CF-001", "CF-006", "CF-007"]:  # T-AUD-587: CF-002 (masking) needs a working catalyst`).

**F3 input and verdict.** The probe uses the `preauth/probe.py` healthy baseline (`gas_hc=15`, `gas_co=0.05`, `gas_co2=15.2`, `gas_o2=0.2`, `gas_nox=20`, `gas_lambda_measured=1.0`, `gas_hc_high=10`, `gas_co_high=0.05`, `gas_co2_high=15.3`, `gas_o2_high=0.1`, `gas_nox_high=20`, `obd_upstream_o2_val=0.45`, `obd_shrtft1=0`, `obd_engine_rpm=800`, `obd_coolant_temp_c=90`, `obd_fuel_sys_status='CL'`, no DTC) and sweeps `obd_longft1`:

- Command: `PYTHONDONTWRITEBYTECODE=1` inline Python calling `wired.composition.diagnose(ui_payload.build_diagnose_payload(w))` with `PYTHONPATH` set to the worktree folders.
- Baseline (`preauth/probe.py <root> healthy`): `NF-001 0.93 banner=success | No fault found: clean combustion`.
- `LTFT = 0`, `5`, `9.9`: `NF-001`, family `no_fault`, confidence `0.930`, `abstained=False`.
- `LTFT = 10`, `12`, `14`, `15`, `20`: **`CF-002`**, family **`catalyst_failure`**, confidence **`0.800`**, `abstained=False`, headline `"Catalytic converter hiding an engine fault (fuel trims high)"`.
- `LTFT = -10`, `-12`, `-15`: `OPTIMAL_HEALTH`, family `no_fault`, confidence `0.000`, `abstained=True`, headline `"The readings match no known fault or healthy pattern"`.

On F3 (`LTFT = +10.0`), `CF-002` is the sole firing candidate (`scored: [('CF-002', 'catalyst_failure', 0.8)]`).
Its raw score is `0.701 + 0.10 (NORMAL_OPERATION) + 0.05 (longft1 >= 10.0) + 0.05 (hc <= 35.0) = 0.901`, clamped at `confidence_ceiling = 0.8`.

## Q2

Six rows in `apps/wired/v7/data/cases_petrol_v7.csv` (314 total: 293 `viable`, 21 `invalid`) carry `expected_fault_code == "CF-002"`.
All six belong to `expected_fault_family == "catalyst_failure"` (23 total: 13 `CF-001`, 6 `CF-002`, 4 `CF-003`).
All six also appear in `labs/comlab/registry/corpus_curated.csv` (252 total; 21 `expected_top_fault_family == "catalyst_failure"`).
Command: inline Python `csv.DictReader` count over `apps/wired/v7/data/cases_petrol_v7.csv` and `labs/comlab/registry/corpus_curated.csv`.

Every cited `source_ref` points to `cases/cases_petrol_master_v5.csv`, which does not exist in the clone (`Get-ChildItem -Recurse -Filter "*master_v5*"` and `git log -n 5 --oneline -- "*master_v5*"` returned empty).
Every row carries `"synthetic"` as the sole unique value across all keys of `provenance_flags_json`.
All six have empty `dtc_confirmed_json` and empty `downstream_o2_v`.
Therefore every row is `NO SOURCE` beyond its own embedded narrative text.

| Case ID | v7 line / curated line | `source_ref` | What the source itself says |
|---|---|---|---|
| `CASE-015` | `63` / `176` | `cases/cases_petrol_master_v5.csv:CASE-015` | `NO SOURCE` (file absent; all `provenance_flags_json` values `"synthetic"`). Embedded text (`cases_petrol_v7.csv:63`, `corpus_curated.csv:176`): `"Gas clean (cat working); LTFT=+14% betrays upstream mechanical wear; downstream O2=0.65V steady (cat functional); silent decline"`. `hc=18 co=0.1 co2=15.0 o2=0.25 nox=50 stft=4.0 ltft=14.0`. |
| `CSV-121` | `132` / `102` | `cases/cases_petrol_master_v5.csv:CSV-121` | `NO SOURCE` (file absent; all `"synthetic"`). Embedded text (`cases_petrol_v7.csv:132`, `corpus_curated.csv:102`): `"Tailpipe clean (cat doing work) but LTFT>12% reveals upstream rich"`. Note the sign contradiction: positive LTFT adds fuel (lean correction), not rich. `hc=30 co=0.1 co2=14.5 o2=0.3 nox=60 stft=5.0 ltft=14.0`. |
| `CSV-122` | `133` / `103` | `cases/cases_petrol_master_v5.csv:CSV-122` | `NO SOURCE` (file absent; all `"synthetic"`). Embedded text (`cases_petrol_v7.csv:133`, `corpus_curated.csv:103`): `"3-way cat masking ring blow-by; gas perfect; trims betray engine wear"`. `hc=35 co=0.12 co2=14.3 o2=0.35 nox=55 stft=6.0 ltft=16.0`. |
| `EXP-N008` | `155` / `117` | `cases/cases_petrol_master_v5.csv:EXP-N008` | `NO SOURCE` (file absent; all `"synthetic"`). Embedded text (`cases_petrol_v7.csv:155`, `corpus_curated.csv:117`): `"1qt/500mi oil burn; cat masks pre-cat HC; LTFT rising = silent decline"`. `hc=25 co=0.2 co2=15.5 o2=0.1 nox=250 stft=4.0 ltft=13.0`. Actual engine verdict is `CF-001` (`0.901`), not `CF-002` (`0.800`). |
| `EXT-232` | `208` / `164` | `cases/cases_petrol_master_v5.csv:EXT-232` | `NO SOURCE` (file absent; all `"synthetic"`). Embedded text (`cases_petrol_v7.csv:208`, `corpus_curated.csv:164`): `"Cat masking oil burn: gas perfect (λ=1.0, HC=25ppm), but LTFT=+12% reveals persistent lean correction. O2 cross-counts normal. LTFT>+10% is the tell for upstream mechanical wear"`. `hc=25 co=0.12 co2=15.0 o2=0.25 nox=50 stft=4.0 ltft=12.0`. |
| `EXT-233` | `209` / `165` | `cases/cases_petrol_master_v5.csv:EXT-233` | `NO SOURCE` (file absent; all `"synthetic"`). Embedded text (`cases_petrol_v7.csv:209`, `corpus_curated.csv:165`): `"Severe oil burn (1qt/500mi); cat completely masks tailpipe. LTFT=+15% is extreme. FF confirms idle-speed operation. Pre-cat gas would show HC>800. Cat doing dangerous work"`. `hc=18 co=0.1 co2=15.2 o2=0.3 nox=35 stft=5.0 ltft=15.0`. |

## Q3

**Verdict: `NO LOCAL SOURCE`.**
No local primary source (law, regulator, standard, OEM manual, or peer-reviewed paper) classifies a positive LTFT (10 % or higher) with clean tailpipe gas as a `catalyst_failure`.

Searches run with `C:/4DApp/.venv-loop/Scripts/python.exe C:/4DApp/ops/lib_search.py query`:
`"fuel trim catalyst"`, `"catalyst masking"`, `"LTFT positive clean exhaust tailpipe"`, `"oil burn fuel trim catalyst"`, `"long term fuel trim lean clean exhaust"`, `"positive LTFT"`, `"oil burning fuel trim lean"`, `"Catalyst_Masking"`.

Local library findings (supporting context, not catalyst-failure support):

- **Positive LTFT means adding fuel for a lean condition, and > ±10 % indicates a possible problem (`TRADE`).** `topics/07_obd_dtc_diagnostics/trade/Reading Performance Information Data (PID) _ Car OBD Diagnostics_ ECU Chip Tuning _ Auto Repair Support.md:134-139`: `"Long Term Fuel Trim (LTFT) -- ... LTFT should typically be within plus or minus five. Positive LTFT numbers indicate the PCM is adding more fuel to compensate for a lean fuel condition. Negative LTFT numbers mean the PCM is delivering less fuel to compensate for a rich fuel condition. If the LTFT is higher than 10 either way, it may indicate a problem."` It does not name catalyst failure or oil burn.
- **No body text in Eastern Manufacturing PDF (`TRADE`).** `topics/05_fuel_mixture_trims/trade/Fuel trim can be a valuable diagnostic tool - Eastern Manufacturing.md:225` contains only the sidebar link `"Fuel trim can be a valuable diagnostic too l"`.
- **Post-cat masking hides lean or misfire or rich exhaust, without naming a positive-LTFT catalyst failure (`answers` / `TRADE`).**
  - `research/answers/yota.md:413-415`: `"the catalytic converter may mask important diagnostic clues which can be gathered with your exhaust analyzer."` Example 1 (`yota.md:437-442`) describes a minor misfire under load with normal post-cat gases and no LTFT threshold. Example 3 (`yota.md:476-482`) describes a rich return-line restriction with `"extremely low"` post-cat O2 and no LTFT threshold.
  - `topics/01_exhaust_gas_analysis/trade/There has been continuous.md:734-756` (MOTOR Magazine, May 2012): a clogged-injector misfire pulls HO2S low, closed-loop enrichment feeds extra fuel, and the catalyst consumes the excess O2 so `"tailpipe levels may look normal!"`. No LTFT threshold or catalyst-failure label is stated.
  - `research/answers/25.answer.md:62`: a spark misfire on a closed-loop car `"prompting the PCM to add positive fuel trim (typically +5 % to +15 % during an ignition misfire11)"` while the catalyst can oxidise the CO (`25.answer.md:63`). This points to misfire, not catalyst failure.
  - `research/answers/25.answer.md:124-131` (963-Q12): on oil-burning worn-ring cars, closed-loop control keeps fast-idle gases near stoichiometry, and the answer directs technicians to `"negative LTFT / PCV fresh-air CO-drop testing (for fuel-diluted oil)"` (`25.answer.md:131`).

Local wiki and audit context (non-primary; confirms the sign mismatch):

- `labs/gaslab/wiki/07_catalyst_postcat_logic.md:113` (`GASWIKI-07 §7.8`): `"Pre-cat (upstream) O₂ stuck rich (> ~0.7 V) + negative LTFT at idle and cruise, while tailpipe λ remains in-window ⇒ masked rich engine (EP-CAT-02)."` This is the opposite LTFT sign from `CF-002`.
- `labs/gaslab/wiki/07_catalyst_postcat_logic.md:95`: oil-burn (ZDDP) poisoning signature is `"HC high, fuel trims ≈ 0 %, within ±10 %"`.
- `labs/obdlab/wiki/OBDLab_KG_Wiki.md:743,752`: positive LTFT means adding fuel (lean), and `NORMAL_OPERATION` spans LTFT `−10 to +10%`.
- `labs/comlab/registry/docs/REGISTRY_AUDIT.md:101`: v1 `ERR-CF-005` used `longft1 ≤ -10.0`.
- `labs/gaslab/audit_tasks/wikiaudit/verdicts.csv:79` (`CK0352`): records `S023` warm-idle HC `0–35 ppm`, which `T-AUD-346` applied to `CF-002` without changing the rule's label or LTFT sign.
- Note: no file under `labs/*/wiki/` contains the literal ID `CF-002` (`Select-String -Path labs/*/wiki/*.md -Pattern "CF-002"` returned zero matches).

**Research question (`external_research` format, matching `C:/4DApp/external_research/RESEARCH_T-AUD-468_20261211.md:71-79`):**

| id | claim | why suspect |
|---|---|---|
| Q01 | Petrol engine (1990–2010), warm, closed loop, healthy tailpipe five-gas reading (HC ≤ 35 ppm, CO ≤ 0.2 %, CO₂ ≥ 14.3 %, O₂ ≤ 0.4 %, λ ≈ 1.0), no P0420/P0430 DTC, and positive LTFT ≥ +10 %: does any primary, OEM, or academic source attribute this pattern to catalytic converter failure or oil-burn catalyst masking rather than an open lean/misfire/fuel-supply fuel-correction condition? State the exact LTFT sign, threshold, and fault class cited. | `CF-002` labels clean gas with `longft1 >= 10.0 %` as `catalyst_failure` ("Catalytic converter hiding an engine fault (fuel trims high)"). Local wiki `GASWIKI-07 §7.8` describes masked-rich with negative LTFT, v1 `ERR-CF-005` used `longft1 ≤ -10.0`, and all six `CF-002` corpus cases are synthetic with no external source (`cases_petrol_master_v5.csv` absent). Related open question: `RESEARCH_T-AUD-468` Q02 covers oil-burning fuel-trim values. |

## Q4

Corpus scan command: inline Python wrapping `registry.integration_shim._apply_competition` and `_score_rule_raw` across all 293 `viable` rows of `apps/wired/v7/data/cases_petrol_v7.csv` (exit 0, `errors=0`).
Measured baseline: `CF-002` fires as a candidate in **34** of 293 viable cases and **wins 7** of them.
The 7 winning cases are:

- 5 expected `CF-002` cases: `CASE-015`, `CSV-121`, `CSV-122`, `EXT-232`, `EXT-233` (each has `cands(1)`, `0.800`).
- 2 non-`CF-002` cases falsely labelled `catalyst_failure`:
  - `era2_016`: expected `misfire/MF-004` (`P0315`), `NORMAL_OPERATION`, `hc=15 co=0.06 co2=15.2 o2=0.2 nox=25 stft=8.5 ltft=11.5`, `cands(1)`.
  - `era2_017`: expected `lean_condition/LC-002` (`P0191`), `TIMING_RETARDED`, `hc=30 co=0.06 co2=14.5 o2=0.4 nox=40 stft=8.0 ltft=10.0`, `cands(1)`.
- The 6th expected `CF-002` case (`EXP-N008`, `nox=250`, `ltft=13.0`, `chem=None`) already loses to `CF-001` (`0.901` against `0.800`).
- In the other 26 losing cases where `CF-002` fires (for example `CASE-012`, `CASE-013`, `CASE-014`, `CASE-016`, `CASE-019`, `CASE-022`, `CASE-026`, `CASE-027`, `CASE-036`, `CSV-095`, `EXT-204`, `EXT-205`, `EXT-207`, `EXT-208`, `EXT-213`, `EXT-229`, `PDF-HI-007`, `REAL-005`, `TC-048`, `case_004`, `case_010`, `case_023`, `case_034`, `era1_008`, `era2_001`, `era3_008`), another rule outscores `CF-002`.

| Option | Change | Viable verdicts moved (of 293) | Corpus labels moved (of 23 `catalyst_failure`) | Effect on F3 (`CL`, `LTFT +10 %`, healthy gas) |
|---|---|---|---|---|
| **A** | Re-label `CF-002` as `'fuel correction, cause open'` (keep firing on clean gas + `longft1 >= 10.0`, leave `catalyst_failure`) | **7** move from `catalyst_failure` to `'fuel correction, cause open'`: `CASE-015`, `CSV-121`, `CSV-122`, `EXT-232`, `EXT-233`, `era2_016`, `era2_017`. `27` losing cases unchanged. | **6** expected labels move (`CASE-015`, `CSV-121`, `CSV-122`, `EXP-N008`, `EXT-232`, `EXT-233`). Note: `EXP-N008` still scores `CF-001` (`0.901`) unless `CF-001` is handled separately. | Moves from `catalyst_failure` (`0.800`) to `'fuel correction, cause open'`. |
| **B1** | Keep `CF-002` in `catalyst_failure`, make `NORMAL_OPERATION` `GATING` | **3** move to abstain (`OPTIMAL_HEALTH 0.0`): `CSV-121` (`FLAT_CAMSHAFT`), `CSV-122` (`FLAT_CAMSHAFT`), `era2_017` (`TIMING_RETARDED`). **4** stay `catalyst_failure`: `CASE-015`, `EXT-232`, `EXT-233`, `era2_016`. | `0` label changes intended (still `catalyst_failure`). | **Does not fix F3:** F3 has `NORMAL_OPERATION`, so it still returns `CF-002 catalyst_failure 0.800`. |
| **B2** | Keep `CF-002` in `catalyst_failure`, require failed-catalyst gas (`hc > 35` or `co2 <= 14.0` or `co > 0.5` or `nox >= 250`) | **7** move to abstain (`OPTIMAL_HEALTH 0.0`): all 7 winners have clean gas (`hc 15–35`, `co 0.06–0.12`, `co2 14.3–15.2`, `nox 25–60`). | Contradicts all 6 `CF-002` rows (except `EXP-N008`, which already hits `CF-001`). | F3 moves to abstain (`OPTIMAL_HEALTH 0.0`), dropping the positive-LTFT signal. |
| **B3** | Keep `CF-002` in `catalyst_failure`, make `P0420`/`P0430` DTC `GATING` (non-gas comparison) | **7** move to abstain (`OPTIMAL_HEALTH 0.0`): none of the 7 winners carry `P0420`/`P0430`. | None of the 6 `CF-002` rows carry a DTC. | F3 moves to abstain (`OPTIMAL_HEALTH 0.0`), dropping the positive-LTFT signal. |
| **B4** | Keep `CF-002` in `catalyst_failure`, require `co2 >= 14.5 %` (S023 warm cat band) | **1** moves to abstain: `CSV-122` (`co2=14.3`). **6** stay `catalyst_failure`: `CASE-015`, `CSV-121`, `EXT-232`, `EXT-233`, `era2_016`, `era2_017`. | `0` label changes intended. | **Does not fix F3:** F3 has `co2=15.2`, so it still returns `CF-002 catalyst_failure 0.800`. |

Command for B1–B4 filter counts: inline Python filtering the 7 winning rows (`CASE-015`, `CSV-121`, `CSV-122`, `EXT-232`, `EXT-233`, `era2_016`, `era2_017`) and checking `cands` length (`cands(1)` for all 7).
No clean-gas condition separates `F3` or `era2_016` from the synthetic `CF-002` cases because `F3` (`hc=15, co=0.05, co2=15.2, o2=0.2, nox=20, lam=1.0`) and `era2_016` (`hc=15, co=0.06, co2=15.2, o2=0.2, nox=25, lam=1.0`) sit inside the same clean-gas envelope.

## Q5

**Recommendation: Option A.**
Re-label `CF-002` to `'fuel correction, cause open'` instead of keeping it in `catalyst_failure`.

Reasons:
1. No local primary source links positive LTFT (`>= 10 %`) on clean gas to catalyst failure (Q3).
2. `CF-002` reversed v1's negative-trim sign (`ERR-CF-005`: `longft1 <= -10.0`), and all six `CF-002` corpus cases are synthetic with no external source file (Q2).
3. Option B either fails to fix F3 and `era2_016` (`B1`, `B4`), or abstains and drops the elevated-LTFT warning (`B2`, `B3`), hiding an open fault on a closed-loop car.
4. Option A stops `CF-002` from making false `catalyst_failure` verdicts on F3, `era2_016` (`P0315`), and `era2_017` (`P0191`) while keeping the fuel-correction warning visible.

Implementation notes for Cowork:
- `labs/comlab/registry/schema_v2.py:82-106` has 16 `FaultFamily` values and no `fuel_correction` value.
  The fix row must decide whether to add a `FaultFamily` member (for example `fuel_correction`) or keep an existing non-catalyst family while setting `display_name` and `description` to `'fuel correction, cause open'`.
- Existing tests asserting `CF-002` details must be updated together: `labs/comlab/registry/tests/test_catalyst_failure_rules.py:76-85,157-166,298-308`, `labs/comlab/registry/tests/test_t_aud_587_nf001_trim_cf002_c2.py:56-65`, and `labs/comlab/registry/tests/test_t_aud_590_clean_gas_support.py:51-56`.
- `EXP-N008` (`nox=250`, no DTC, `ltft=13.0`) still hits `CF-001` (`0.901`); treat that as a separate check, not part of `CF-002`.
- Coordinate with `T-AUD-1180` (`PROGRESS.md:91`), which leaves the `CF-002` label to `T-AUD-1123`.

Proposed row:
- **Goal:** Re-label `CF-002` from `catalyst_failure` ("Catalytic converter hiding an engine fault (fuel trims high)") to `'fuel correction, cause open'` (and update its `description`, `competition_group` / `fault_family` decision, and the six synthetic `CF-002` corpus labels) so healthy gas with positive LTFT (`>= 10 %`) reports an open fuel correction instead of a catalyst failure.
- **Pass line:** On F3 (`CL`, `LTFT +10 %`, healthy gas), `era2_016`, and `era2_017`, `diagnose()` no longer returns `fault_family == "catalyst_failure"` and instead reports `'fuel correction, cause open'`. `CASE-015`, `CSV-121`, `CSV-122`, `EXT-232`, and `EXT-233` match the new label in `cases_petrol_v7.csv` (and `corpus_curated.csv`). All updated registry tests pass, and `T-AUD-587` (`NF-001` disqualified at `|LTFT| >= 10 %`) still passes.
- **Files:** `labs/comlab/registry/rules/catalyst_failure.json` (or new rule file if moved), `labs/comlab/registry/schema_v2.py` (only if adding a `FaultFamily` member), `labs/comlab/registry/integration_shim.py:1380` (comment/guard check only if `rule_id` changes), `apps/wired/v7/data/cases_petrol_v7.csv`, `labs/comlab/registry/corpus_curated.csv`, `labs/comlab/registry/tests/test_catalyst_failure_rules.py`, `labs/comlab/registry/tests/test_t_aud_587_nf001_trim_cf002_c2.py`, `labs/comlab/registry/tests/test_t_aud_590_clean_gas_support.py`.
- **Tier:** 2 (cross-file rule + corpus label + test update; coordinate with `T-AUD-1180` on total-trim reading).

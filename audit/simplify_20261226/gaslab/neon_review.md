# Second-Model Review — GASLab Root-Cause Simplification (T-AUD-1291)

Reviewed against `C:/4DApp/repo` (`audit-T-AUD-fixes-20261211`, HEAD `d8cd9a72`; code unchanged since `8f9e66cf`, diff is `PROGRESS.md` only) using in-memory monkeypatches/ontology mutations (read-only on clone) across member probes, adversarial probes, and the full v7 corpus (293 viable cases x 2 modes = 586 runs, both per-group and all 7 combined).

## G1: CONFIRM

- **Cause (`rule_engine.py:160-195`, ontology `TIMING_RETARDED`, `FLAT_CAMSHAFT`):** Verified. Base healthy reading (`HC=15, CO=0.05, CO2=15.0, O2=0.2, NOx=30`) computes `lambda_chem = 1.0074`; `_coc_adjust_normal_bounds` tightens `HIGH` DNA `NORMAL_OPERATION` to `lambda [0.995, 1.005]` and `co.max = 0.008` (`1219`), pushing healthy readings into `TIMING_RETARDED`. `NOx=60` (`1168`) fails `NORMAL_OPERATION` (`nox.max=50`) and lands in `['FLAT_CAMSHAFT']`.
- **Removal & adversarial probe:** In-memory patch dissolves `1167`, `1219`, and `1168`'s wrong `FLAT_CAMSHAFT` label. Two confirmed caveats: (1) G1 alone regresses `1246 HC 80 -> 35` from `FLAT_CAMSHAFT` (rank `3.46`) to `WORN_VALVE_SEALS` (rank `4.45`, `MW-002 0.85`), confirming G2 must land before G1; (2) `NOx 50` vs `60` + `P0011` still flips `OPTIMAL_HEALTH 0.0~` to `CT-007 0.9 warning` because `NORMAL_OPERATION` keeps `nox.max=50`.
- **v7 safety:** BASIC `0` moved, `0` new FH (`rf 238->238`); FULL_CITROEN10 `2` moved (`CSV-068`, `YAML-CSV68`: `VL-002~ -> OPTIMAL_HEALTH~`, exp `no_fault`, `rf 235->237`), `0` new FH; `0` diffs vs `g1.json`.
- **Domain / Simpler:** Euro CO ceilings cite DVSA Table 1; healthy idle NOx `50` vs `GAS_VOCABULARY §10.5 = 100` is `NEEDS SOURCE` (already noted in report). Follow-up dead references in COMLab: `integration_shim.py:295,1542,1572` (`FLAT_CAMSHAFT`, `TIMING_RETARDED`).

## G2: NARROW preserve Rule 7.6 `CATALYST_OVERWHELMED` (`has_dead_both`) precedence when removing `_resolve_candidates([], ...)` from `_definitive_match`

- **Cause (`resolution.py:528-608`, ontology `WORN_*`, `POA_SIGNATURE`):** Verified on `1241`, `1245`, `1246 HC 300`, `1248 idle only`, `1160`. Minor probe note: `gl_probes.py` `"1246 HC 75 -> 35"` passes `HC=80` and hit `FLAT_CAMSHAFT` (`3.46 < 4.45`) in baseline; `"1248 HC 200 idle and 2500, CO up"` has `lchem_high=0.9974 < 1.00` so it hit `UNCLASSIFIED`/`EGR_STUCK_OPEN` in baseline (`O2=0.4` at 2500 gives `lchem_high=1.0022` -> `WORN_ENGINE`).
- **Removal defect (measured):** `g2.diff` deletes `rpm_routed = _resolve_candidates([], ...)` from `_definitive_match` (`rule_engine.py:522-527`) claiming it only served the `WORN_PISTON_RINGS` route. False: calling `apply_differentiators([], ...)` in `_definitive_match` ALSO executed `has_dead_both -> CATALYST_OVERWHELMED` (`resolution.py:663-668`) and `toa_clean_idle and toa_nox_spike -> TIMING_OVER_ADVANCED` (`resolution.py:524-525`) before bound matching. Removing that call silently breaks dead-catalyst detection whenever `HC >= 200, CO >= 0.5, CO2 < 13.5, O2 > 0.5, NOx <= 100`, because `INCOMPLETE_COMBUSTION` (rank `78.17`) beats `CATALYST_OVERWHELMED` (rank `148.15`):
  - `era3_018` (`HC 400->350, CO 0.8->0.6, CO2 12.5->12.8, O2 1.2->0.8, NOx 48->55`): base `CATALYST_OVERWHELMED` (`CF-001~`) -> exact G2 `INCOMPLETE_COMBUSTION` (`CT-007`). **`REPORT.md` never explained this v7 move**, silently claiming `+1/+1` right-family gain from a broken catalyst path.
  - `dead_cat_250_1.2` (`HC 250->220, CO 1.2->1.1, CO2 12.8->12.9, O2 0.8->0.8, NOx 60->70`): base `CATALYST_OVERWHELMED/VALID` -> exact G2 `INCOMPLETE_COMBUSTION/VALID`.
- **v7 safety:** Exact G2 (deleting `_resolve_candidates([], ...)`) moved `3/3` (`era3_018`, `EXP-N018`, `MECH-005`), `0` new FH, `rf 238->239 / 235->236`, `0` diffs vs `g2.json`. Narrowed G2 (preserving `has_dead_both` precedence) moved only `2/2` (`EXP-N018`, `MECH-005`), `0` new FH, `rf 238->238 / 235->235`, and kept `dead_cat_250_1.2` as `CATALYST_OVERWHELMED`.
- **Domain / Simpler:** Backed by `external_research/answers/64.answer.md`, `64.followup.answer.md`, `01.answer.md:187`. Note `pt_g2_wired.txt` ran on an early pre-POA-removal tree and was never re-run on final G2.

## G3: NARROW settle T-AUD-1144 contract, bound `fuel_trim_high` above in `_separate_evap_by_trim_fade`, and document `era2_010`

- **Cause (`EGR_STUCK_OPEN`, `GDI_INTAKE_VALVE_CARBON`, `rule_engine.py:609-656`, `resolution.py:142-218`):** Verified. `1166` emitted `EGR_STUCK_OPEN` (BMW) / `GDI_INTAKE_VALVE_CARBON` (Citroen); `1218` de-cat `CO .91` / `NOx 101` emitted `EVAP_CANISTER_SATURATED` (`RM-005`) without trim evidence.
- **Removal & adversarial probes:**
  - In-memory G3 dissolves `1166` (`ALL UNCLASSIFIED/VALID`) and `1218` (`CO .91`, `NOx 101`, `CO .4 HC 200`, `CO .4 O2 .7` -> `UNCLASSIFIED` in full mode; basic mode `1218` still emits `CF-004` via VINLab T-AUD-1208). `EVAP control` keeps GASLab `EVAP_CANISTER_SATURATED/VALID` (though wired COMLab emits `RM-001 1.0`, not `RM-005`, because `RM-005` has `obd: []`).
  - **Defect 1 (unbounded upper trim):** `_separate_evap_by_trim_fade` checks `fuel_trim <= -12.0 and fuel_trim_high >= fuel_trim * 0.5` with no upper cap, so `fuel_trim=-20, fuel_trim_high=+15` (wildly positive at 2500 RPM, not fading to 0%) evaluates `True`. Cap `fuel_trim_high` (e.g. `<= 5.0` or `abs(fuel_trim_high) <= abs(fuel_trim) * 0.5`) and keep `.get()` defensively.
  - **Defect 2 (accepted test break):** Breaks 3 cases of `test_t_aud_1144_decat_needs_closed_loop.py` (`OL_FAULT`, absent status, no OBD -> `UNCLASSIFIED` -> COMLab `OPTIMAL_HEALTH~` with `fault_family="no_fault"`). Must settle that contract in the same row.
- **v7 safety:** BASIC `1` moved (`era3_005`: `RM-005 -> OPTIMAL_HEALTH~`, `rf 238->237`), FULL_CITROEN10 `2` moved (`era2_010`: `MW-010 -> SF-010`, exp `sensor_fault`, unexplained in Ruling 3; `era3_005`: `RM-005 -> OPTIMAL_HEALTH~`, `rf 235->235`), `0` new FH, `0` diffs vs `g3.json`.
- **Domain:** EVAP trim fade (`-12%`, ratio `0.5`) is backed by `external_research/answers/26.answer.md:114`.

## G4: NARROW author only with COMLab T-AUD-1272 (fix `LC-003` stealing `YAML-CSV95`), account for `CO 0.6 O2 3.0 -> UNCLASSIFIED`, and review `sum > 17.5` + `trims 0`

- **Cause (`rule_engine.py:70-131, 427-438, 544-549`, ontology `EXHAUST_AIR_LEAK`):** Verified. Causes the `CO .09/.10`, `NOx 100/101`, and `20%/40%` flips between `LC-001` and `EL-001`.
- **Removal & adversarial probes (3 gaps):**
  1. **Unexplained v7 move to un-reworded `LC-003`:** In-memory G4 moves `YAML-CSV95` (BASIC & FULL) from `EL-001` to `LC-003` (`"Air flow sensor dirty or reading low (lean mixture)"`, `0.95`, with `maf=None`!), and `TC-048` from `EL-001` to `EL-001~` (tying `LC-003` at `1.0`). `REPORT.md` Ruling 2 omits both and only reworded `LC-001`.
  2. **Unmentioned probe regression:** `CO .6 O2 3 leak collision` (`HC=60, CO=0.6, CO2=12.5, O2=3.0, NOx=60, lam=1.1378`) moves from `EXHAUST_AIR_LEAK | EL-001 0.95` to `UNCLASSIFIED | OPTIMAL_HEALTH 0.0~` because `LEAN_MIXTURE` caps `co.max = 0.5`. (`1163 10 % air`, `O2=2.3, CO2=13.7`, stays `UNCLASSIFIED` both before and after because `LEAN_MIXTURE` requires `O2 >= 2.5, CO2 <= 13.6`.)
  3. **Closed-loop `trims 0` symmetry break:** On `1163 40 % air, trims 0` (`CO2=9.1, O2=8.48, sum=17.61, stft=0, ltft=0`), closed-loop trims at `0%` physically rule out intake leak / fuel starvation; deleting the `sum > 17.5` + flat-trim split emits `LEAN_MIXTURE/EXTERNAL_O2_SUSPECT -> LC-001 0.95` still naming intake leak and too little fuel at `0.95`.
- **v7 safety:** BASIC & FULL `5/5` moved (`era1_016`, `era3_019`, `CSV-095` -> `LC-001`; `TC-048` -> `EL-001~`; `YAML-CSV95` -> `LC-003`), `rf 238->234 / 235->231`, `0` new FH, `0` diffs vs `g4.json`.
- **Domain:** Dry-gas stoichiometry (`Hcv=1.7261, OCV=0.0175`) confirms 5-gas-only indistinguishability: undiluted `lam=1.20` (`CO2=12.97%, O2=3.69%, sum=16.67%`) matches 20% air dilution (`CO2=12.59%, O2=4.19%, sum=16.78%, lam=1.232`), and `lam=1.60` (`9.60% / 8.19% / 17.79%`) matches 40% air (`9.45% / 8.38% / 17.83%`). That symmetry holds without trims, not with closed-loop trims `= 0%`.

## G5: NARROW use `round(..., 6)` (or `Decimal`) instead of `round(..., 2)`, and keep a single `reading_high` guard at `classify()` entry

- **Cause (`validity_gates.py:27`, `process.py:49`, 6 `reading_high` checks):** Verified. `0.01 + 13.7 + 0.29 = 13.999999999999998 < 14.0`, `0.76 + 15.3 + 1.94 = 18.000000000000004 > 18.0` (`1170`); `1289` 2500 reading sum `17.7` (`EXTERNAL_O2_SUSPECT`) passed `process.py:49` (`== INVALID`) and confirmed `WORN_VALVE_SEALS`.
- **Removal & adversarial probes (2 defects):**
  1. **`round(..., 2)` shifts real 3-decimal readings by +/-0.005:** Measured: `(co=0.004, co2=13.99, o2=0.002)` has exact sum `13.996 < 14.0` but `round(..., 2) == 14.0` (`VALID`); `17.504` rounds to `17.50` (`VALID` instead of `EXTERNAL_O2_SUSPECT`); `18.004` rounds to `18.00` (`EXTERNAL_O2_SUSPECT` instead of `INVALID`). `round(..., 6)` fixes float noise (`13.999999999999998 -> 14.0`, `18.000000000000004 -> 18.0`) with zero threshold drift. (Checked `dilution_gate` at `6.0`: `0.1+5.9 == 6.0`, `0.01+5.99 == 6.0`, no float drift.)
  2. **Direct `classify()` callers lose protection:** Dropping all 6 `sample_validity(reading_high)` checks in `rule_engine.py`/`resolution.py` leaves `classify()` unguarded when called directly (all 4 failures in `ptf_g5_gaslab.txt`). Guarding `reading_high` once at `classify()` entry (while `process()` still drops non-VALID for payload fields + `high_dropped`) keeps single-owner clarity and protects direct callers.
- **v7 safety:** `0/0` moved, `0` new FH, `0` diffs vs `g5.json`.
- **Domain:** `14.0` floor `NEEDS SOURCE` (already noted in report).

## G6: NARROW deduplication is valid, but member `1058` (idle gas names no cam direction) is only papered over

- **Cause (`rule_engine.py:470-520, 564-586` vs `resolution.py:427-505`):** Verified that `_definitive_match` duplicated cam timing and fired `CAM_TIMING_ADVANCED` on `1058 idle only HC 1100 O2 2.0` (`NOx=60`).
- **Removal & adversarial probes (member papered over):**
  - `1058 idle only HC 1100 O2 2.0` only stopped emitting a cam direction in G6 because `NOx=60` sits outside both boxes (`0-15` / `10-40`).
  - Measured idle-only probes AFTER G6 that STILL emit a specific cam direction from idle gas alone (because `_cam_direction_unknown` at `rule_engine.py:678` only triggers when BOTH boxes survive):
    - `GasReading(hc=1200, co=0.3, co2=13.0, o2=2.5, nox=10)` (idle only): base `CAM_TIMING_ADVANCED` -> **after G6: `CAM_TIMING_RETARDED_MAF`** (`surv=['POA_SIGNATURE', 'CAM_TIMING_RETARDED_MAF']`).
    - `GasReading(hc=400, co=0.3, co2=13.5, o2=1.5, nox=20)` (idle only): base `CAM_TIMING_ADVANCED` -> **after G6: `CAM_TIMING_ADVANCED`** (`surv=['CAM_TIMING_ADVANCED']`).
  - Also measured expected box-limit cost: `GasReading(hc=800, co=5.0, co2=11.8, o2=0.2, nox=20)` + 2500 `(hc=400, co=2.5, co2=12.8, o2=0.2, nox=200)` flips from `CAM_TIMING_RETARDED_MAP` to `VACUUM_REGULATOR_DIAPHRAGM_RUPTURE` (box caps idle NOx at 10; 0 in v7).
  - Either narrow G6's claim to deduplication only, or make `_cam_direction_unknown` catch any single-box idle-only cam survivor.
- **v7 safety:** `0/0` moved, `0` new FH, `0` diffs vs `g6.json`.
- **Domain:** Kept 2500 RPM cam bands cite only our own wiki (`NEEDS SOURCE`, already noted in report).

## G7: NARROW make `validity: SampleValidity` required in `_definitive_match` instead of leaving `validity: SampleValidity | None = None` unguarded

- **Cause (DEAD items):** Verified 0 production references across `repo/apps/` and `repo/labs/` for `LambdaBand`, `GasBehavior`, `CatalystStatus`, `find_overlaps`, `is_resolved`, `_ranges_overlap`, `appears_in_states` (`resolution.py:402-406`), and the 5 unreachable ontology boxes (`EGR_STUCK_CLOSED`, `VVT_FAILURE`, `EGR_DILUTION_MISFIRE`, `SAMPLE_INVALID`, `COOLANT_LEAK_INTERNAL`).
- **Removal defect (measured):** `g7.diff` deletes `if validity is None: validity = sample_validity(reading)` (`rule_engine.py:434-435`) while leaving `validity: SampleValidity | None = None` in `_definitive_match`'s signature (`rule_engine.py:419`). Any direct call with default `validity=None` now skips `if validity == SampleValidity.INVALID:` on invalid gas (`sum=9.1`, `HC=2000, CO=0.1, CO2=5.0, O2=4.0, NOx=10`) and returns `(ChemicalSignature.IGNITION_MISFIRE, None)` instead of `(SAMPLE_INVALID, INVALID)`. Fix by making `validity: SampleValidity` required (no default `None`) or keeping the 2-line guard.
- **v7 safety:** `0/0` moved, `0` new FH, `0` diffs vs `g7_final.json`.
- **Simpler / leftover:** `audits.py:_state_set` (lines 66-73) only parses `appears_in_states` and is now also dead; `HIGH_COMBUSTION_TEMP`'s `egr_equipped == false` edge stays asymmetric after `EGR_STUCK_CLOSED` removal (not dead, leave noted).

## Other

- **Combined G1..G7 in-memory v7 check (not run by worker):** BASIC `9` moved (`rf 238->234`), FULL_CITROEN10 `12` moved (`rf 235->234`), `0` new FALSE-HEALTHY, `0` exceptions — exact union of single-group moves with no destructive cross-group interaction on v7.
- **Duplicate-session / mixed-output audit (2026-12-26 13:36-13:55 overlap & 14:07-14:09 foreign writes):**
  - Written inside `13:36-13:55`: `patches/g4.py`..`g7.py` (13:43:40-48), `runvar.sh` (13:43:49), `g5.diff`/`g3.diff` (13:46:14-37), `probes_g5.txt`/`pdiff_g5.txt`/`probes_g3.txt`/`pdiff_g3.txt` (13:46:49-54), `g5.json`/`g3.json` (13:51:56-57, finishing 1s apart). All verified clean (`0` diffs against our fresh in-memory runs).
  - Live collision / foreign-session artefacts: `run_g6.txt` (14:06:34) logs `rm: cannot remove .../tw_simp_gaslab/g6: Directory not empty` / `mkdir: File exists`; `runw.sh` (14:07:23) and `tw_simp_gaslab/work` (14:09:09) were written by a second session AFTER 13:55; `run_g7.txt` (14:19:03) ends with `OSError: [Errno 22] Invalid argument` and `g7.json` (14:19:03) was flagged void by `REPORT.md` (though dict-equal to `g7_final.json` at 14:26:05).
  - Stale/mismatched artefact: `pt_g2_wired.txt` (12:39:01, 4 failures in `test_oil_cases.py`) ran on an earlier G2 tree with POA still present, while `g2.diff` (12:36:19) and `g2.json` (12:38:46) point to a deleted `tw_simp_gaslab/g2p`; wired pytest was never re-run on final G2.

VERDICT: APPROVE-WITH-NARROWING

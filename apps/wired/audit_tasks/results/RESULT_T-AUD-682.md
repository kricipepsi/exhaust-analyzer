# Result

## Status
completed

## Summary
Built `audit/logic_20261213/probes/T-AUD-682/source_strength.py` and generated `audit/SOURCE_STRENGTH_20261219.csv` ranking all weakly sourced (`PARTLY` or `DESIGN_PARAMETER`) facts whose code claims lie in COMLab rule JSONs (`labs/comlab/registry/rules/*.json`), the GASLab ontology (`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`), or the integration shim (`labs/comlab/registry/integration_shim.py`).

- **Matched population:** 237 distinct facts across 259 claim sites (238 in `labs/comlab/registry/rules/*.json`, 21 in `labs/comlab/registry/integration_shim.py`, 0 in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` because `claims_gaslab.csv` currently has no YAML rows).
- **v7 corpus run:** 314 total cases in `apps/wired/v7/data/cases_petrol_v7.csv` → 311 ran via `wired.diagnose()`, 3 skipped (raised).
- **CSV breakdown:** 79 rows with `case_count > 0`, 159 rows with `case_count == 0`, 21 shim rows with `case_count == n/a`.

### Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T23:34:16Z | 2026-12-18T23:39:17Z | 5.0 | ABSENT |

### Top 30 Weakly Sourced Numbers Grouped by Topic

Grouped by owning fault family (all top 30 rows come from COMLab rule JSONs; ordered by highest `case_count` in each group):

1. **misfire (`MF-001` — 69 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/misfires/`, `D:/4DLab/library/gases/`, `D:/4DLab/library/wiki GASLab/`) for the two gas thresholds; `F0255` is an internal scoring weight (corpus calibration).
   - Rank 1: `F0220` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `MF-001`, `hc ≥ 200.0 ppm` (`misfire.json:20`)
   - Rank 2: `F0254` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `MF-001`, `o2 ≥ 1.5 % vol` (`misfire.json:28`)
   - Rank 3: `F0255` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `MF-001`, `base_weight 0.851 score` (`misfire.json:56`)

2. **rich_mixture (`RM-001` — 54 cases) — Check first: research prompt / corpus calibration** (only an internal COMLab `base_weight` appears in top 30; `D:/4DLab/library/fuel_system/` & `D:/4DLab/library/gases/` cover chemistry thresholds, not COMLab rule weights).
   - Rank 4: `F0327` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `RM-001`, `base_weight 0.9 score` (`rich_mixture.json:45`)

3. **catalyst_failure (`CF-001` — 36 cases; `CF-002` — 7 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/catalyst/`, `D:/4DLab/library/gases/`, `D:/4DLab/Fuel Trim Diagnostics Across Fault Families/dokumen.pub_critical-topics-in-exhaust-gas-aftertreatment-1nbsped-978-0863802423.pdf`) for `CF-001` `nox ≥ 250.0 ppm`; the three scoring weights/ceilings are internal calibration parameters.
   - Rank 5: `F0128` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `CF-001`, `nox ≥ 250.0 ppm` (`catalyst_failure.json:20`)
   - Rank 6: `F0130` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `CF-001`, `base_weight 0.851 score` (`catalyst_failure.json:45`)
   - Rank 25: `F0133` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `CF-002`, `base_weight 0.701 score` (`catalyst_failure.json:99`)
   - Rank 26: `F0134` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `CF-002`, `confidence_ceiling 0.8 score` (`catalyst_failure.json:101`)

4. **lean_condition (`LC-001` — 34 cases; `LC-002` — 4 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/gases/`, `D:/4DLab/library/fuel_trim/`, `D:/4DLab/library/fuel-trim/`, `D:/4DLab/library/wiki GASLab/`) for `lambda_chem > 1.05`; the two `base_weight` entries are internal calibration parameters.
   - Rank 7: `F0206` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `LC-001`, `lambda_chem > 1.05 -` (`lean_condition.json:8`)
   - Rank 8: `F0209` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `LC-001`, `base_weight 0.85 score` (`lean_condition.json:61`)
   - Rank 29: `F0212` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `LC-002`, `base_weight 0.91 score` (`lean_condition.json:107`)

5. **sensor_fault (`SF-001` — 21 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/perception/`, `D:/4DLab/library/o2_sensor/`, `D:/4DLab/library/oxygen-sensors/`, `D:/4DLab/library/O2NBvsWB.md`) for the `lambda_perception_delta < -0.05` O2-bias threshold (follow with a research prompt if OEM/SAE tolerances are absent locally); `F0339` is an internal scoring weight.
   - Rank 9: `F0338` (`DESIGN_PARAMETER`, `DIAGNOSTIC_THRESHOLD`) — `SF-001`, `lambda_perception_delta < -0.05 -` (`sensor_fault.json:20`)
   - Rank 10: `F0339` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `SF-001`, `base_weight 0.85 score` (`sensor_fault.json:37`)

6. **no_fault (`NF-001` — 17 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/gases/`, `D:/4DLab/library/wiki GASLab/`) for healthy-idle `hc ≤ 50.0 ppm`; **research prompt** for `F0522` (`120.0 degC` coolant overheat exclusion gate, as `D:/4DLab/library/` has no dedicated cooling/overheat folder); `F0274`/`F0275` are internal scoring parameters.
   - Rank 11: `F0268` (`PARTLY`, `TYPICAL_RANGE`) — `NF-001`, `hc ≤ 50.0 ppm` (`no_fault.json:14`)
   - Rank 12: `F0274` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `NF-001`, `base_weight 0.93 score` (`no_fault.json:78`)
   - Rank 13: `F0275` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `NF-001`, `confidence_ceiling 0.93 score` (`no_fault.json:80`)
   - Rank 14: `F0522` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `NF-001`, `coolant temp gate 120.0 degC` (`no_fault.json:63`)

7. **exhaust_leak (`EL-001` — 13 cases) — Check first: research prompt / corpus calibration** (only an internal `base_weight` appears in top 30).
   - Rank 15: `F0176` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `EL-001`, `base_weight 0.851 score` (`exhaust_leak.json:37`)

8. **ecu_fault (`EF-001` — 8 cases; `EF-003` — 8 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/ecu/`, `D:/4DLab/library/fuel_trim/`, `D:/4DLab/library/fuel-trim/`, `D:/4DLab/library/perception/`) for `longft1 ≥ 14.0 %`, `shrtft1 ≥ 20.0 %`, and `|lambda_perception_delta| > 0.05` (follow with a research prompt if ECU-specific trim/perception boundaries are not documented locally); the four weights/ceilings are internal calibration parameters.
   - Rank 16: `F0152` (`DESIGN_PARAMETER`, `DIAGNOSTIC_THRESHOLD`) — `EF-001`, `lambda_perception_delta > 0.05 -` (`ecu_fault.json:14`)
   - Rank 17: `F0153` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `EF-001`, `longft1 ≥ 14.0 %` (`ecu_fault.json:22`)
   - Rank 18: `F0154` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `EF-001`, `shrtft1 ≥ 20.0 %` (`ecu_fault.json:30`)
   - Rank 19: `F0155` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `EF-001`, `base_weight 0.8 score` (`ecu_fault.json:46`)
   - Rank 20: `F0156` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `EF-001`, `confidence_ceiling 0.9 score` (`ecu_fault.json:48`)
   - Rank 21: `F0162` (`DESIGN_PARAMETER`, `DIAGNOSTIC_THRESHOLD`) — `EF-003`, `lambda_perception_delta > 0.05 -` (`ecu_fault.json:129`)
   - Rank 22: `F0163` (`DESIGN_PARAMETER`, `DIAGNOSTIC_THRESHOLD`) — `EF-003`, `lambda_perception_delta < -0.05 -` (`ecu_fault.json:137`)
   - Rank 23: `F0168` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `EF-003`, `base_weight 0.75 score` (`ecu_fault.json:180`)
   - Rank 24: `F0169` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `EF-003`, `confidence_ceiling 0.85 score` (`ecu_fault.json:182`)

9. **cam_timing (`CT-007` — 6 cases) — Check first: research prompt** (skim `D:/4DLab/library/mechanical/` & `D:/4DLab/library/ignition-timing/` first, then use a research prompt to substantiate the cam-timing-specific `hc ≥ 180.0 ppm` threshold; `F0120` is an internal scoring weight).
   - Rank 27: `F0118` (`PARTLY`, `DIAGNOSTIC_THRESHOLD`) — `CT-007`, `hc ≥ 180.0 ppm` (`cam_timing.json:239`)
   - Rank 28: `F0120` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `CT-007`, `base_weight 0.8 score` (`cam_timing.json:264`)

10. **ignition_fault (`IF-002` — 3 cases) — Check first: `D:/4DLab` local literature** (`D:/4DLab/library/ignition/`, `D:/4DLab/library/ignition-timing/`, `D:/4DLab/library/dtc/`) for the adjacent knock-sensor DTC range (`F0185` at rank 31); `F0080` (`1.0 -`) at rank 30 is an internal score cap reference.
    - Rank 30: `F0080` (`DESIGN_PARAMETER`, `INTERNAL_PARAMETER`) — `IF-002`, `1.0 -` (`ignition_fault.json:57`)

## Files changed
- `audit/logic_20261213/probes/T-AUD-682/source_strength.py` (CREATE)
- `audit/SOURCE_STRENGTH_20261219.csv` (CREATE)
- `apps/wired/audit_tasks/progress_notes/T-AUD-682.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-682.md` (CREATE)

## Commands executed
- Baseline & preconditions: `git status --porcelain`, `git branch --show-current`, `git rev-parse --short HEAD`, precondition file checks.
- Worktree import verification: `PYTHONPATH="$PWD\labs\gaslab;$PWD\labs\comlab;$PWD\apps\wired" C:/4DApp/.venv/Scripts/python.exe -c "import gaslab, comlab, wired; ..."`
- Static checks: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `audit/logic_20261213/probes/T-AUD-682/source_strength.py`.
- Verification Step 1–3: ran `source_strength.py` from `apps/wired`, inspected `audit/SOURCE_STRENGTH_20261219.csv` header/line-count/rows, checked `git status --porcelain`.

## Validation evidence
- `py_compile`: exit 0
- `ruff check`: exit 0 (`All checks passed!`)
- `ruff check --select S`: exit 0 (`All checks passed!`)
- `pyright`: exit 0 (`0 errors, 0 warnings, 0 informations`)
- Verification Step 1 (`source_strength.py` from `apps/wired`, `tail -3`):
  ```
  T-AUD-682 source_strength summary: wrote audit/SOURCE_STRENGTH_20261219.csv
  kept_facts=237 matched_rows=259
  v7_cases_run=311 v7_cases_skipped=3 total_v7=314
  ```
- Verification Step 2 (`audit/SOURCE_STRENGTH_20261219.csv` header & line count):
  ```
  fact_id,status,class,file,line,owner,case_count,value,unit
  260
  ```
- Row invariants: 259 data rows, `bad_owner=0`, `bad_count=0`, `sort_order=OK`.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification Step 1 printed `kept_facts=237 matched_rows=259` and `v7_cases_run=311 v7_cases_skipped=3 total_v7=314`; Step 2 printed exact header `fact_id,status,class,file,line,owner,case_count,value,unit` and `260` lines (> 1); Step 3 `git status --porcelain` shows only the 4 authorised paths (no commits per agy worktree lane rule). |
| 2 | MET | Programmatic check over all 259 rows of `audit/SOURCE_STRENGTH_20261219.csv`: `bad_owner=0`, `bad_count=0`, `sort_order=OK` (79 nonzero counts, 159 zeros, 21 `n/a` last). |
| 3 | MET | `git status --porcelain` contains only the 4 paths listed in `### Files to touch ###`. |

## Decisions the task did not specify
1. **Per-claim-site row granularity:** Emitted one CSV row per matching `(fact_id, member claim)` site (259 rows across 237 distinct facts) because `file`, `line`, `owner`, `value`, and `unit` are per-claim attributes.
2. **Module-level shim constants:** 5 matched lines in `labs/comlab/registry/integration_shim.py` (L133, L134, L138, L139, L143) are module-level constants outside any `def`; named their owners `<module>:<CONSTANT_NAME>` with `case_count = n/a`.
3. **Single-pass GASLab `chemical_state` capture:** Wrapped `wired.composition._run_gaslab` in memory inside `try/finally` during the single pass over the v7 corpus so each case runs `diagnose()` once while recording both winning `rule_id` and GASLab `chemical_state`.
4. **Deterministic tie-breaking:** Ties in `case_count` are sorted by `(fact_id, file, int(line))`.

## Pre-existing changes preserved
None (worktree started clean at `508e0b41`).

## Rollback
Untracked files only (no commits made in this worktree per lane rule); delete the 4 created files to revert to `508e0b41`.

## Remaining risks or uncertainties
- `apps/wired/audit_tasks/codeaudit/claims_gaslab.csv` currently contains 0 rows pointing at `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (all its rows reference `.py` modules), so 0 ontology rows appear in `audit/SOURCE_STRENGTH_20261219.csv`. The script's YAML resolver and `chemical_state` counter are implemented and ready if ontology claims are added to `claims_gaslab.csv` later.
- 3 of the 314 v7 cases raised an exception in `diagnose()` and were skipped per R3.
- Many top-30 rows (18 of 30) are `INTERNAL_PARAMETER` COMLab scoring weights/ceilings (`base_weight`, `confidence_ceiling`) rather than physical diagnostic thresholds; the 12 domain thresholds (`DIAGNOSTIC_THRESHOLD` / `TYPICAL_RANGE`) are clearly distinguished in the CSV `class` column and the grouped summary above.


## Cowork review correction (2026-12-19)
26 of the 30 top-list `file:line` cites above disagreed with the CSV `line` column (the CSV lines match the files at base 508e0b41). Cowork rewrote those cites from the CSV row of the same fact, file and owner; nothing else changed.

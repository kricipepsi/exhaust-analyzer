# T-AUD-670 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-670 (whole-program logic audit, charter). Tier 3 (a new construction: the trace capture and
its checker); runs on the agy lane, Neon high, effort medium. Docs-and-audit-script row with no production code:
Cowork review plus the lane review (Opus 5.5 medium), since T-AUD-671..678 build on it.

### Verified context ###
1. `wired.composition._diagnose` stages, read on 19ad7f47 (`sed -n 175,260p apps/wired/wired/composition.py`):
   `decode_vin` / `lab.dnalab.build` / `_build_fallback_vin_dna`, `_derive_horizon`, overrides, `_incomplete_input`,
   `_out_of_range_input`, `_run_gaslab`, `_run_obdlab`, `_run_dtclab`, `LabPipelineAggregator(...).process(request)`.
2. UI entry `apps/ui/ui_payload.py::build_diagnose_payload(widgets)` (line 1044 on 19ad7f47); read helpers
   `abort_banner`, `distinct_family_siblings`, `input_echo_rows` in the same file.
3. P1..P3: the command in the task's Pinned values table, run by Cowork on 19ad7f47, printed
   `era3_014 NF-001 no_fault 0.93`, `era1_005 LC-001 lean_condition 1.0`, `era1_002 MF-001 misfire 1.0`.
   Output keys of `diagnose(...).model_dump()`: `session_id, execution_meta, diagnostic_verdict,
   performance_analytics, fault_enrichment, user_input_echo_audit`.
4. Selection: the first case per family (`no_fault`, `lean_condition`, `misfire`) that is `PASS` in run
   20261213_193414, not accuracy-excluded, and has `obd`, `dtc` and `vin` in `row_to_raw_inputs`.
5. Labs print log lines on stdout (`FaultAtlasRouter loaded ...`, `symptom_prior v2: ...`); Verification greps
   only `TRACE|ERROR|OK`.
6. v7 path bypasses the UI (`row_to_raw_inputs`); the row asks for the UI form, so R1 builds widgets and records the
   deviations instead of pinning the UI-path verdict.

### Rulings and the tradeoff that lost ###
- One row, not split: the charter's sections 5-6 (classes, reading list) are short and read sections 2-3. Lost: a
  separate reading-list row; it would re-read the same map.
- Capture by patching the composition functions, not by OpenTelemetry spans. Lost: the `apps/wired/trace/` Jaeger
  path; it needs a collector and is Linux-pinned.
- UI-path verdict not pinned: a difference is a finding for the auditors. Lost: stop on a mismatch; it would block
  the charter on a defect the audit is meant to find.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | the script is the deliverable; observable: three TRACE lines and the OK line, k >= 7 |
| step 2 | DEFERRED | observable: `ERROR boundary B4`, `exit=1` on a charter copy without B4 rows |
| step 3 | DEFERRED | only this row's files |

### Exclusivity ###
Creates only `repo/audit/logic_20261213/`. Parallel with every row that does not touch it (T-AUD-760, 710, 752, 722
run now).

### Progress hook ###
T-AUD-670: logic-audit charter; 3 UI-to-verdict traces, 7 boundaries with invariants.

### Cold read ###
skipped, plan-gated: Plan NONE and no trigger fired (new task, no contradiction grep hit).

### Correction history ###
(none)

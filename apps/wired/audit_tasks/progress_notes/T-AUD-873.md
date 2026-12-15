# T-AUD-873 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-873_logic_fix_ns_rpm_gate_873(1).md` (T-AUD-776 D9, `audit/logic_20261213/triage/S4.md:27`).

## Baseline (First action, 2026-12-15T00:31:51Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `57c18af9`.
- Preconditions: `checked`, no `MISSING` line.
- Verification on BASE:
  1. `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8 vs no non_starter rule (descriptions: differentiated from misfire by rpm < 400 and CO2 < 5 %)`
  2. `746 passed, 5 skipped in 6.53s`
  3. (no output)
  4. `284 passed in 61.23s (0:01:01)`
  5. (empty)

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `57c18af9`; the `rpm lt 400` rows have `"tier": "SUGGESTIVE"` at `non_starter.json:21` (NS-001) and `:75` (NS-002), as the triage row cites (`grep -n` on the file).
- (b) The NEW test fails on BASE because NS-001/NS-002 score 0.8 at rpm 800 (the rpm row is SUGGESTIVE, so an unmet rpm row does not block the rule); failure line recorded below after the red run.
- (c) Independent expected value: `_gating_passes` (`integration_shim.py:751`) returns False when any GATING OBD row is unmet, so with the rpm row GATING, rpm 800 fails `lt 400` and `_score_rule` returns `None` for both rules; rpm 200 with CO2 2.0 still meets every GATING row and scores. NS-003 (`:136`) already uses this pattern.
- (d) No contradiction. The triage row says "check the `co2 lt 5.0` row's role": R1 pins the fix to the rpm rows only and "smallest change"; the co2 row stays SUGGESTIVE (see Assumptions).
- (e) Teach-back: flip the `rpm lt 400` OBD row of NS-001 and NS-002 from SUGGESTIVE to GATING so a running engine (rpm 800, CO2 12) no longer scores a no-start rule. Decisive check: the probe prints `NOREPRO D9` and the NEW test `test_t_aud_776_d9.py` asserts `_score_rule(...) is None` for both rules at rpm 800, CO2 12, red on BASE and green after.

## Assumptions worked past

- Registry base count is 746 passed, 5 skipped, not the 744 the task recorded at authoring; earlier rows on this branch added tests. The after count is compared with 746 (SOFT; no blocker needed, the reviewer can see both numbers).
- The `co2 lt 5.0` row stays SUGGESTIVE: R1 names only the rpm gate, and the rpm gate alone turns the probe to NOREPRO. Making CO2 gating too would be a second behaviour change outside R1.
- With rpm GATING, an observation that lacks rpm no longer scores NS-001/NS-002 (an absent PID fails a GATING row). That is the NS-003 behaviour the triage row asks to copy.

## Red run (R2 test on BASE)

`tests/test_t_aud_776_d9.py`: `E       assert 0.8 is None` for NS-001 (LEAN_MISFIRE) and NS-002 (RICH_MISFIRE), rpm 800, CO2 12. The guard cases (rpm 200, CO2 2) passed. This is the failure R1 names.

## After the R1 edit (lines 21 and 75: SUGGESTIVE -> GATING)

1. `NOREPRO D9`
2. `1 failed, 749 passed, 5 skipped`: `tests\test_non_starter_rules.py::test_ns001_rpm_suggestive` ("NS-001: missing rpm < 400 SUGGESTIVE OBD evidence"). This test asserts the defect itself, so R3 allows a re-pin.
4. `2 failed, 294 passed` (the 294 includes tests that parallel rows added): `tests/test_t_coma_3b_cranking_gas.py::test_real_003_flooded_names_ns002` and `::test_case_007_no_fuel_names_ns001`, both `'NS-NO-RULE' != 'NS-00x'`.
- Attribution: with `non_starter.json` restored to BASE, `test_t_coma_3b_cranking_gas.py` gives `5 passed`.
- Cause: `labs/comlab/registry/integration_shim.py:363` maps `"rpm"` only from `("ff", "engine_rpm")`. Corpus REAL-003 and case_007 carry `engine_rpm` under `obd` (800 and 300) and have no freeze-frame rpm, so rpm is absent and the GATING row blocks. REAL-003 (rpm 800) is blocked even if rpm reached the rule.
- Lint on the new test: py_compile and `ruff check` clean. `ruff --select S` reports S101 `assert` (2): sibling tests use the same `assert` style. pyright NOT RUN (the run stopped first).

## Blocked

HARD, R3 stop (b). The two T-COMA-3b tests above fail because of the R1 edit, and they do not assert the D9 defect. Record: `progress_notes/T-AUD-873.blocker.json` (validator `OK`). Settling command is in the record.
Decisions Cowork must make: (i) make the shim read rpm from the live OBD `engine_rpm` as well, so case_007 still scores; (ii) rule on REAL-003, a `will_not_start` case with rpm 800 that R1 now blocks (corpus data or ruling); or (iii) re-pin the T-COMA-3b tests.
State left: no commit. `non_starter.json` restored with `git restore`. The patch and the new test are archived in `C:/4DApp/recheck/T-AUD-873/` (`non_starter_rpm_gating.patch`, `test_t_aud_776_d9.py`). I moved the test out of the tree because it is red on BASE and would fail the registry suite of parallel rows.
Parallel-row files seen in `git status` and left untouched: `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py`, `labs/comlab/comlab/schemas/ingestion.py`, `apps/ui/tests/test_t_aud_677_d2.py`, `apps/wired/tests/test_t_aud_676_d2.py`, `labs/comlab/tests/test_t_aud_778_d4.py`, progress notes T-AUD-853/855/880.

## VERIFICATION GATE

Not clean: step 1 NOREPRO (with patch), step 2 1 failed (R3 re-pin candidate), step 4 2 failed (stop), step 5 tree restored. With the patch reverted the tree is at BASE for this row's files.

## CODE REVIEW

Diff (now reverted) was two lines, `"tier": "SUGGESTIVE"` -> `"tier": "GATING"` at `non_starter.json:21,75`. The co2 row was left SUGGESTIVE. Nothing committed.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to hand-back | 2026-12-15T00:31:51Z | 2026-12-15T00:37:46Z | 5 | ABSENT |

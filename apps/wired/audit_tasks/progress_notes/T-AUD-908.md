# T-AUD-908 progress note

Row T-AUD-908 (T-AUD-778 D7). Branch `audit-T-AUD-fixes-20261211`. BASE `145aecdf`.

## Readiness

- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; BASE `145aecdf`;
  preconditions printed `checked` with no `MISSING` line.
- (b) The NEW test fails for the intended reason on BASE: `assert 'freeze_frame_pids' not in {...} = OBDLiveDataPayload.model_fields`
  and `assert not True  where True = hasattr(ingestion, 'FreezeFramePIDs')` (2 failed).
- (c) Independent expected value: the probe returns NOREPRO when `freeze_frame_pids` is not in
  `OBDLiveDataPayload.model_fields` (`D7.py:20-22`), which is the same condition as the decisive NEW test case.
- (d) No contradiction prevents the work. One soft finding (R3 re-pin, see below).
- (e) Teach-back: remove `FreezeFramePIDs` and `OBDLiveDataPayload.freeze_frame_pids` from COMLab, and the wired
  producer that fills it, and drop the construction from the four named test files. The decisive check is the probe
  `NOREPRO D7` plus the NEW test `test_t_aud_778_d7.py` going green, with both suites green.

## Baseline (BASE `145aecdf`)

```
# 1. REPRO D7 readers of obd_live_data.freeze_frame_pids in labs/comlab=0 vs >=1 (ingestion.py:220,223 name SF-001/002/003/007/009 and SF-006; the shim reads ff.o2_voltage_b1s1 and obd.downstream_o2_v, integration_shim.py:361,364)
# 2. 1288 passed, 5 skipped in 13.15s
# 3. 319 passed in 82.01s (0:01:22)
# 4. (empty)
```

## R1 reader grep

`grep -rn "freeze_frame_pids\|FreezeFramePIDs" labs apps --include=*.py` at BASE. No production reader of COMLab's
`obd_live_data.freeze_frame_pids`. Hits outside the edit scope, all left alone:
- `labs/obdlab/**` and `labs/obdlab/tests/**`: OBDLab's own dict (stays per R1).
- `apps/wired/v7/load_corpus.py:222`: builds the OBDLab input dict from CSV, not a COMLab reader.
- `labs/comlab/comlab/schemas/vocabulary.py:613`: docstring text of `suppress_obd_live_pids`, not a reader.

## Assumptions worked past

- Line drift: the task cites `ingestion.py:208-224` and `:375`, `composition.py:20`, `:609-610`, `:640`. At BASE they are
  `ingestion.py:217-232` (model) and `:384` (field); `composition.py:20`, `:680-682`, `:712-713`. The task says "near";
  same code, so not a stop.
- `composition.py:713` (`# consumer: fault_atlas_router SF-001/.../009 O2-voltage evidence`) is the consumer comment of
  the removed field (field-then-comment pattern of the block), so it goes with it.
- `mock_obd_lab.py` builds the model as a dict under the key `"freeze_frame_pids"` (None or a dict). Those keys are the
  construction; I drop them. `OBDLiveDataPayload` does not forbid extra keys, so this changes no test outcome.
- `test_fault_atlas_router.py` helper keeps its `obd_o2_voltage` / `obd_o2_downstream` parameters (no caller passes
  them). Removing them is adjacent cleanup the task does not authorise.

## Soft findings

- SCOPE (R3): `test_fault_atlas_router.py:418-420` asserts `payload.freeze_frame_pids` (the D7 mirror itself). R1 says
  "change no assertion", but these three lines assert the defect and cannot pass after R1. R3 allows a re-pin in a
  separate commit; the triage row also cites `:406-420`. I remove the three lines in their own commit; the NEW test pins
  the absence.
- `mock_obd_lab.coil_arc_under_load(misfire_cylinder)` and the router-test helper's `obd_o2_voltage` /
  `obd_o2_downstream` parameters are now unread. They stay: removing them is adjacent cleanup outside the
  "construction only" scope.
- Removing the `FreezeFramePIDs` import made ruff I001 fire on the `composition.py` import block (it was clean at BASE).
  I applied `ruff check --select I001 --fix` to that file. It only reorders the two single-name `GasLabPayload` /
  `OBDLiveDataPayload` import blocks ahead of the `OrchestratorInboundRequest` block. No names change.

## Commits

- `319c6fd3` fix(T-AUD-908): code and test edits of R1 and R2 (7 paths).
- `f5c8ccef` test(T-AUD-908): R3 re-pin of `test_obd_live_data_payload_mirrors_named_obd_evidence`. This drops the three
  `payload.freeze_frame_pids` asserts.
- Before the re-pin, the comlab suite printed `1 failed, 1290 passed, 5 skipped`. The only failure was
  `tests/unit/test_fault_atlas_router.py::test_obd_live_data_payload_mirrors_named_obd_evidence`.

## VERIFICATION GATE

```
# 1. NOREPRO D7 field removed
# 2. 1291 passed, 5 skipped in 12.39s
# 3. 319 passed in 50.34s
# 4. (only parallel-row lines, see RESULT)
```
- Step 2 count: 1288 base + 2 NEW (`test_t_aud_778_d7.py`) + 1 from the parallel row's untracked
  `registry/tests/test_t_aud_775_d8.py` (1 test, `--collect-only`). No failed or error.
- Step 3: 319 = base. This row adds no wired test.
- Mutant: I restored BASE `ingestion.py` (`git show 145aecdf:...`) and ran the NEW test: `2 failed`
  (`assert 'freeze_frame_pids' not in ...model_fields`, `assert not True ... hasattr(ingestion, 'FreezeFramePIDs')`).
  Then I ran `git restore`.
- py_compile: OK on all 7 files. ruff: clean (after the I001 sort). ruff S: only S101 (`assert` in tests), the same counts
  as BASE for the edited tests, plus 2 in the NEW test.
- pyright: 0 errors in `ingestion.py`, `test_t_aud_778_d7.py`, `mock_obd_lab.py` and `test_t_aud_718_bdd_orphans.py`.
  The remaining errors are in `composition.py:283,401,758-768`, and in `test_fault_atlas_router.py` and
  `test_symptom_prior.py` (keyword arguments the model does not declare: `ve_pct`, `maf_status` and similar). None is on
  a changed line.
- Import sanity (`from wired import diagnose`): `import ok`. `audit/tools/isolation.py`: `violations: 1` (<= 4).
- Anti-orphan: this row adds no field, key or function.
- `bash audit/tools/baseline.sh`: NOT RUN. Parallel rows have uncommitted edits in the shared tree, so a repo-wide
  baseline cannot be attributed to this row. The two suites that cover the touched files (steps 2 and 3) ran.

## CODE REVIEW

- Scope: every changed line is a removal of `FreezeFramePIDs` / `freeze_frame_pids`, or the I001 import reorder that
  the removal forced. CLEAN.
- Contracts: the removed field's `# consumer:` comment went with it. The shim read path (`ff.o2_voltage_b1s1`) is not
  touched. CLEAN.
- Provenance: no new literal. Boundaries: no new import. CLEAN.
- Tests: no assertion weakened, except the R3 re-pin of the three asserts on the removed field (soft SCOPE finding).
- Verdict: CLEAN-WITH-FINDINGS (R3 re-pin).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-15T23:29:43Z | 2026-12-15T23:36:55Z | 7 | ABSENT |

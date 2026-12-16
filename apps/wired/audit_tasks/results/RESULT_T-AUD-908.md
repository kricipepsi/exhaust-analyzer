# Result

## Status
completed

## Summary
I removed COMLab's dead `FreezeFramePIDs` model and the `OBDLiveDataPayload.freeze_frame_pids` field
(`labs/comlab/comlab/schemas/ingestion.py`), and the wired producer (import, the `freeze_frame` build and the field
keyword, `apps/wired/wired/composition.py`). The four named test files no longer construct the model. The NEW
`labs/comlab/tests/unit/test_t_aud_778_d7.py` pins the absence. The probe changes from REPRO to `NOREPRO D7 field removed`.
OBDLab's own `freeze_frame_pids` dict and the shim's `ff.o2_voltage_b1s1` read did not change. One R3 re-pin, in a
separate commit.

## Files changed
- `labs/comlab/comlab/schemas/ingestion.py`: removed `FreezeFramePIDs` and the field (19 lines removed).
- `apps/wired/wired/composition.py`: removed the import, `freeze_frame` build (3 lines), and
  `freeze_frame_pids=freeze_frame,` with its `# consumer:` comment. ruff I001 import reorder (see Decisions).
- `labs/comlab/tests/unit/test_fault_atlas_router.py`: removed the import and 2 constructions (commit 1). R3 re-pin:
  3 asserts on the removed field (commit 2).
- `labs/comlab/tests/unit/test_symptom_prior.py`, `labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py`: removed the
  import and 1 construction each.
- `labs/comlab/tests/fixtures/mock_obd_lab.py`: removed 8 `"freeze_frame_pids"` dict entries (6 `None`, 2 dicts).
- `labs/comlab/tests/unit/test_t_aud_778_d7.py`: NEW (2 cases).
- `apps/wired/audit_tasks/progress_notes/T-AUD-908.md`, this RESULT.

## Commands executed
- First action and preconditions (see the note): clean status, branch `audit-T-AUD-fixes-20261211`, BASE `145aecdf`,
  `checked`.
- `grep -rn "freeze_frame_pids\|FreezeFramePIDs" labs apps --include=*.py` (R1 reader grep, see the note).
- Verification steps 1-4 on BASE and after the change. Red gate and mutant run of the NEW test.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` on the 7 code/test files.
- `from wired import diagnose` import sanity; `audit/tools/isolation.py`.

## Validation evidence
| step | BASE | after |
|---|---|---|
| 1 probe | `REPRO D7 readers of obd_live_data.freeze_frame_pids in labs/comlab=0 vs >=1 ...` | `NOREPRO D7 field removed` |
| 2 comlab | `1288 passed, 5 skipped` | `1291 passed, 5 skipped` (= 1288 + 2 NEW + 1 parallel-row test, see below) |
| 3 wired | `319 passed` | `319 passed` |
| 4 status | empty | only parallel-row lines (below) |

- Step 2's extra +1 is `labs/comlab/registry/tests/test_t_aud_775_d8.py` (untracked, 1 test, a parallel row's file).
- Absence of the earlier decisive failure: the probe no longer prints `REPRO`; steps 2 and 3 have no `failed` or `error`.
- Red gate: the NEW test on BASE gave `2 failed`: `assert 'freeze_frame_pids' not in ... OBDLiveDataPayload.model_fields`
  and `assert not True where True = hasattr(ingestion, 'FreezeFramePIDs')`. Mutant (BASE `ingestion.py` restored
  temporarily): the same 2 failed. After the change: `2 passed` (inside step 2).
- Step 4 lines at the finish, all from parallel rows and left alone: `M labs/comlab/comlab/schemas/vocabulary.py`,
  `M labs/comlab/registry/schema_v2.py`, `M labs/comlab/registry/tests/test_charging_system_rules.py`,
  `M labs/comlab/registry/tests/test_schema_v2.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-903.blocker.json`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-903.md`, `?? labs/comlab/registry/tests/test_t_aud_775_d8.py`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Steps 1-4 after-state as above (`NOREPRO D7 field removed`; `1291 passed, 5 skipped`; `319 passed`; only parallel-row lines). |
| 2 | MET | The NEW test on BASE: `2 failed`, failure lines recorded in the note § Readiness (b). |
| 3 | MET | `git show --stat 319c6fd3 f5c8ccef`: only `### Files to touch ###` paths; `f5c8ccef` is the R3 re-pin. |

## Decisions the task did not specify
- R3 re-pin: `test_fault_atlas_router.py::test_obd_live_data_payload_mirrors_named_obd_evidence` asserted
  `payload.freeze_frame_pids` (the defect itself). I removed those 3 asserts in their own commit `f5c8ccef`. I did not
  replace them, because the NEW test pins the absence. Soft SCOPE finding.
- ruff I001 in `composition.py` came from the removed import (BASE was clean). I applied `ruff --select I001 --fix`. It
  only reorders the `comlab.schemas.ingestion` import blocks.
- `composition.py` consumer comment of the removed keyword (`# consumer: fault_atlas_router SF-001/.../009 O2-voltage
  evidence`) removed with the keyword.
- `mock_obd_lab.py`: I read the `"freeze_frame_pids"` dict keys (including `None`) as the "construction" and dropped them.
- Now-unread parameters (`coil_arc_under_load(misfire_cylinder)`, router helper `obd_o2_voltage` /
  `obd_o2_downstream`) stay: removing them is adjacent cleanup.
- Cited line numbers had drifted (e.g. `composition.py:609-610,640` is now `:680-682,712-713`). The task says "near",
  so this is not a stop.
- `labs/comlab/comlab/schemas/vocabulary.py:613` docstring still mentions `freeze_frame_pids`. That file is not in
  `### Files to touch ###`, and a parallel row has it modified, so it stays.

## Pre-existing changes preserved
All parallel-row lines in step 4 are untouched and unstaged. Every commit was made by pathspec.

## Rollback
`git -C repo revert f5c8ccef 319c6fd3` on the task branch (and the docs commit that holds this RESULT).

## Remaining risks or uncertainties
- `bash audit/tools/baseline.sh`: NOT RUN, because parallel rows' uncommitted edits in the shared tree make a repo-wide
  baseline non-attributable. Steps 2-3 cover the touched files.
- pyright reports errors on these files that I did not cause (`composition.py:283,401,758-768`; undeclared keyword
  arguments in `test_fault_atlas_router.py` and `test_symptom_prior.py`). None is on a changed line.
- Cowork must resync the claim registers or wiki CSVs that name `FreezeFramePIDs` (out of scope).

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 145aecdf..HEAD   (before the docs commit; other rows' commits interleave)
595a3b0c audit: accept T-AUD-914 915
fac60145 audit: re-cut probe T-AUD-779/D6 (reserved note is NOREPRO; T-AUD-915)
f5c8ccef test(T-AUD-908): R3 re-pin test_obd_live_data_payload_mirrors_named_obd_evidence, drop asserts on removed freeze_frame_pids (T-AUD-778 D7)
55d96543 docs(T-AUD-915): progress note and result
319c6fd3 fix(T-AUD-908): remove dead COMLab freeze_frame_pids mirror and its wired producer (T-AUD-778 D7)
97d1584f audit: re-cut probe T-AUD-779/D5 (no declaration is NOREPRO; T-AUD-914)
5a68fa68 fix(T-AUD-915): mark GasLab LambdaBand, GasBehavior, CatalystStatus as reserved contract surface (T-AUD-779 D6)
68e61c33 audit: accept T-AUD-896 (inline)
01c868de docs(T-AUD-896): VINLab wiki 10.8 - unknown euro is None (wired UNKNOWN), not EURO_1 (T-AUD-678 D5); vinlab-wiki register resync
5b2443e1 docs(T-AUD-914): progress note and result
ae333352 audit: accept T-AUD-895 906 907
ce0a90c6 fix(T-AUD-914): remove orphan ObdEmissionsView from OBDLab (T-AUD-779 D5)
bed4fe1c audit: accept T-AUD-910 916
32af3fce audit: re-cut probes T-AUD-777/D5 and T-AUD-779/D7 to accept the area rows' alternative fixes (T-AUD-906, 916)
```
This row's commits: `319c6fd3`, `f5c8ccef`, and the docs commit with the note and this RESULT. All are on
`audit-T-AUD-fixes-20261211`.

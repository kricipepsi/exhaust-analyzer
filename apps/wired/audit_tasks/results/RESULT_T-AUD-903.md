# Result

## Status
completed

## Summary
The registry `DTCRoutingTag` (`labs/comlab/registry/schema_v2.py`) now holds exactly DTCLab's 17 values. I removed
`GPF_HISTORY` and `UNKNOWN_FORMAT`: no production reader uses them (R1 grep). The class docstring now says the enum is
equal to DTCLab's 17 values. The stale `CYLINDER_FLUID_MISFIRE` "not yet in DTCLab" note is gone. The COMLab
`DTCRoutingTag` docstring (`labs/comlab/comlab/schemas/vocabulary.py`) now says "this 17-value enum". Probes D8 and D11
print NOREPRO. The new set-equality test was red on BASE and is green now. Two existing tests pinned the defect count
19, and I re-pinned them to 17 under R3. There are 3 soft findings in
`apps/wired/audit_tasks/progress_notes/T-AUD-903.blocker.json` (validator: `OK`).

## Files changed
- `labs/comlab/registry/schema_v2.py`: removed 2 enum members, rewrote the class docstring (commit `651ee9e0`)
- `labs/comlab/comlab/schemas/vocabulary.py`: "19-value" changed to "17-value" on line 439 (commit `651ee9e0`)
- `labs/comlab/registry/tests/test_t_aud_775_d8.py`: NEW, `test_registry_routing_tags_equal_dtclab` (commit `651ee9e0`)
- `labs/comlab/registry/tests/test_schema_v2.py`: R3 re-pin of `test_dtc_routing_tag_count`, `>= 19` changed to `== 17` (commit `cf6d3a56`)
- `labs/comlab/registry/tests/test_charging_system_rules.py`: R3 re-pin of `test_no_routing_tag_added`, `== 19` changed to `== 17` (commit `cf6d3a56`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-903.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-903.blocker.json`,
  this RESULT (docs commit)

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD`, giving BASE `145aecdf`
- Preconditions loop: `checked`
- R1 grep: `grep -rno "GPF_HISTORY\|UNKNOWN_FORMAT" labs apps --include=*.py --include=*.json --include=*.yaml | cut -d: -f1 | sort | uniq -c`
- Verification steps 1-6, on BASE and after the commits (outputs in the note)
- Red gate: `pytest -q tests/test_t_aud_775_d8.py` on BASE
- Gates: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`,
  the import-sanity check, `audit/tools/isolation.py`
- Count accounting: `git archive fac60145` into `C:/4DApp/recheck/T-AUD-903`, then the comlab and registry suites with and without this row's 5 files

## Validation evidence
After the commits (HEAD `cf6d3a56`):
1. `NOREPRO D8` (base: `REPRO D8 registry=19 dtclab=17 extra=['GPF_HISTORY', 'UNKNOWN_FORMAT'] missing=[] vs equal sets`)
2. `NOREPRO D11 docstring count matches 17 or is gone` (base: `REPRO D11 docstring 19-value vs len(DTCRoutingTag)=17`)
3. `772 passed, 5 skipped` (base `771 passed, 5 skipped`, +1 new test)
4. no output
5. `1291 passed, 5 skipped`. The base at authoring was `1288 passed, 5 skipped`, but HEAD moved to `fac60145` (parallel
   commits). On a clean copy of `fac60145`: `1290 passed, 5 skipped` without this row and `1291 passed, 5 skipped` with
   it, so the difference is +1 new test.
6. Lines for this row: only the note and the blocker record, committed in the docs commit. Lines for other parties,
   left alone: `apps/wired/audit_tasks/DISPATCH.md`, `apps/wired/audit_tasks/PROGRESS.md`,
   `apps/wired/audit_tasks/T-AUD-975_rich_vs_o2_bias_low_975(3).md`, `apps/wired/audit_tasks/authoring/T-AUD-975.author.md`
   (Cowork), `apps/wired/audit_tasks/progress_notes/T-AUD-908.md` (T-AUD-908).

The previous decisive failure is gone. Before R1, the new test failed with
`AssertionError: extra=['GPF_HISTORY', 'UNKNOWN_FORMAT'] missing=[]`. After R1, it passes.

Gates: ruff `All checks passed!`; pyright `0 errors, 0 warnings, 0 informations`; import sanity `import ok`;
`ruff --select S` shows only S101 (pytest asserts, already present in both edited test files); isolation `violations: 1`
(the new test's dtclab import, finding 1, inside the "4 or fewer" gate).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-6 after the commits, listed above |
| 2 | MET | On BASE: `tests\test_t_aud_775_d8.py:13: AssertionError: extra=['GPF_HISTORY', 'UNKNOWN_FORMAT'] missing=[]` |
| 3 | MET | `git show --stat 651ee9e0 cf6d3a56`: only the 3 R1/R2 paths and the 2 R3 re-pin paths |

## Decisions the task did not specify
- `test_charging_system_rules.py::test_no_routing_tag_added` also pinned the defect count (`== 19`). I treated it as an
  R3 re-pin, not as a stop (b), because it asserts the D8 defect itself. Soft SCOPE finding 3.
- The new test imports `dtclab.schemas.vocabulary` as R2 names it, although the skill forbids cross-lab imports inside
  `labs/`. Soft CONTRADICTION finding 1. To undo it, use a literal 17-value set.
- R3 re-pin of `test_dtc_routing_tag_count`: I used `== 17` (R2), not the triage row's "equals DTCLab's set". The new
  test covers set equality.
- The docstring's source path is now `labs/dtclab/dtclab/schemas/vocabulary.py`, the real path in this clone. The old
  path `DTCLab/code/...` does not exist here.
- The new test file has one test case only. There is no separate guard case.

## Pre-existing changes preserved
I did not stage or edit any other row's files. The parallel commits `145aecdf..fac60145` and `595a3b0c` belong to other
parties.

## Rollback
`git revert cf6d3a56 651ee9e0` on `audit-T-AUD-fixes-20261211` (plus the docs commit, if needed).

## Remaining risks or uncertainties
- The graphify caches (`labs/*/graph/**`) still name the removed members. They are generated artefacts, not readers.
- `audit/tools/baseline.sh` was NOT RUN: the task's Verification does not name it.
- T-AUD-985 (serial, same `schema_v2.py`) runs after this row and changes the `VVT_HISTORY` comment line. I did not touch that line.

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`

`git -C repo log --oneline 145aecdf..HEAD` (before the docs commit; this row's commits are the top two, the rest belong to parallel rows and Cowork):
```
cf6d3a56 test(T-AUD-903): R3 re-pin test_dtc_routing_tag_count and test_no_routing_tag_added from 19 to 17 routing tags (T-AUD-775 D8)
651ee9e0 fix(T-AUD-903): registry DTCRoutingTag equals DTCLab's 17 values; drop GPF_HISTORY, UNKNOWN_FORMAT; fix 19-value docstrings (T-AUD-775 D8, T-AUD-778 D11)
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

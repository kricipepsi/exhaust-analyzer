# T-AUD-903 progress note

Task: `apps/wired/audit_tasks/T-AUD-903_logic_fix_registry_routing_tags_equal_dtclab_903(1).md`.
Defect: T-AUD-775 D8 (twin T-AUD-778 D11), `audit/logic_20261213/triage/S6.md:15,27`.

## Baseline

First action (`git status --porcelain; git branch --show-current; git rev-parse --short HEAD`):
- status: empty at first action
- branch: `audit-T-AUD-fixes-20261211`
- `BASE` = `145aecdf`

Preconditions: `checked`, no `MISSING` line.

R1 reader grep (`grep -rno "GPF_HISTORY\|UNKNOWN_FORMAT" labs apps --include=*.py --include=*.json --include=*.yaml | cut -d: -f1 | sort | uniq -c`):
- `labs/comlab/registry/schema_v2.py` (the enum lines and docstring)
- `labs/comlab/registry/tests/test_schema_v2.py` (1, the docstring of `test_dtc_routing_tag_count`)
- graphify caches only: `labs/comlab/registry/graph/v2_tests/**`, `labs/dtclab/graph/v1_baseline/**`, `labs/dtclab/graph/v2_current/**`
- No production reader. No hand-back stop (b).

Verification on BASE:
1. `REPRO D8 registry=19 dtclab=17 extra=['GPF_HISTORY', 'UNKNOWN_FORMAT'] missing=[] vs equal sets`
2. `REPRO D11 docstring 19-value vs len(DTCRoutingTag)=17`
3. `771 passed, 5 skipped in 9.88s`
4. restore of `case_library.html`: no output
5. `1288 passed, 5 skipped in 20.39s`
6. Only parallel-row lines: `labs/obdlab/obdlab/schemas/__init__.py`, `labs/obdlab/obdlab/schemas/dna_view.py`,
   `apps/wired/audit_tasks/progress_notes/T-AUD-914.md`, `labs/obdlab/tests/unit/test_t_aud_779_d5.py` (T-AUD-914). On
   one run, two lines also showed for `audit/logic_20261213/probes/T-AUD-777/D5.py` and `.../T-AUD-779/D7.py`. They were
   gone on the next run, and this row does not touch them.

Isolation scan on BASE (`$PY audit/tools/isolation.py`): `violations: 0`.

## Readiness

- (a) Starting state matches: branch, empty status at first action, D8/D11 REPRO, counts 771+5 / 1288+5 equal to the
  task's authoring values.
- (b) The new test `test_registry_routing_tags_equal_dtclab` must fail on BASE with extra `{'GPF_HISTORY', 'UNKNOWN_FORMAT'}`.
- (c) Independent value: `$PY -c "from dtclab.schemas.vocabulary import DTCRoutingTag as D; print(len(D))"` prints 17;
  registry has 19; the difference is exactly `GPF_HISTORY`, `UNKNOWN_FORMAT` (probe D8 agrees). After R1: 17, equal sets.
- (d) No contradiction blocks implementation. Two soft findings are in `T-AUD-903.blocker.json` (see below).
- (e) Teach-back: drop `GPF_HISTORY` and `UNKNOWN_FORMAT` from the registry `DTCRoutingTag`, and correct the "19" docstrings
  in `schema_v2.py` and `comlab/schemas/vocabulary.py` to 17. The decisive check is that probes D8 and D11 print NOREPRO
  and the new set-equality test passes, with no other test failing except the R3 re-pin.

## Assumptions worked past

- SOFT CONTRADICTION: R2 makes the new test in `labs/comlab/registry/tests/` import `dtclab.schemas.vocabulary`. That is
  a cross-lab import inside `labs/` (skill review axis 4, AGENTS.md rule 5). I follow R2 literally, as probe D8 does.
  `audit/tools/isolation.py` goes from 0 to 1, which is still inside the skill's "4 or fewer" gate. To undo this,
  replace the import with a literal 17-value set.
- SOFT SCOPE (R3, as the task expects): `test_dtc_routing_tag_count` asserts `>= 19`, so it pins the defect. I re-pin
  it to `== 17` in a separate commit that names it. The triage row (S6.md:15) says "assert the registry set equals
  DTCLab's set" instead. The new test covers that, so I follow R2's `== 17` for the re-pin.
- The registry enum comment lines of the remaining 17 members are not changed, including `VVT_HISTORY` (T-AUD-985).
- SOFT SCOPE (found after R1): `test_charging_system_rules.py::test_no_routing_tag_added` asserts `n == 19`, the defect
  count, and failed after R1 (`2 failed, 770 passed, 5 skipped` in the registry suite, together with
  `test_dtc_routing_tag_count`). It asserts the D8 defect itself, so R3 covers it. I re-pinned it to 17 in the R3
  commit, whose message names it. This is finding 3 in the blocker record.
- HEAD moved during the row: parallel rows committed `145aecdf..fac60145` (T-AUD-908, 914, 915, 896 and Cowork accepts).
  While T-AUD-908 was still uncommitted, its `ingestion.py` edit made the comlab suite fail one test
  (`test_fault_atlas_router.py::test_obd_live_data_payload_mirrors_named_obd_evidence`, `freeze_frame_pids`). T-AUD-908
  then committed its own re-pin `f5c8ccef`, and the test passes now. This row does not touch that file.

## Red gate

On BASE, before R1: `tests\test_t_aud_775_d8.py:13: AssertionError: extra=['GPF_HISTORY', 'UNKNOWN_FORMAT'] missing=[]`
(`1 failed`). This is the reason R1 names. The mutant "revert R1" is this BASE state.

## Commits

- `651ee9e0` fix: R1 code and the new test
- `cf6d3a56` test: R3 re-pins (`test_dtc_routing_tag_count`, `test_no_routing_tag_added`)
- a third commit: this note, the blocker record and the RESULT

## VERIFICATION GATE

After the commits (HEAD `cf6d3a56`):
1. `NOREPRO D8`
2. `NOREPRO D11 docstring count matches 17 or is gone`
3. `772 passed, 5 skipped in 4.21s`
4. no output
5. `1291 passed, 5 skipped in 11.61s`
6. My files: only this note and `T-AUD-903.blocker.json` (they go into the docs commit). Other lines are not mine:
   `apps/wired/audit_tasks/DISPATCH.md`, `apps/wired/audit_tasks/PROGRESS.md`, `apps/wired/audit_tasks/T-AUD-975_rich_vs_o2_bias_low_975(3).md`,
   `apps/wired/audit_tasks/authoring/T-AUD-975.author.md` (Cowork), `apps/wired/audit_tasks/progress_notes/T-AUD-908.md` (T-AUD-908).

Count accounting against the moved HEAD: I ran a throwaway copy (`git archive` of `fac60145` into `C:/4DApp/recheck/T-AUD-903`):
- without this row: comlab `1290 passed, 5 skipped`, registry `771 passed, 5 skipped`
- with this row's 5 files: comlab `1291 passed, 5 skipped`, registry `772 passed, 5 skipped`

So each suite gains exactly the 1 new test, with no failures.

Task-end gates (touched files: `schema_v2.py`, `comlab/schemas/vocabulary.py`, `test_t_aud_775_d8.py`, `test_schema_v2.py`, `test_charging_system_rules.py`):
- `py_compile`: ok
- `py -m ruff check`: `All checks passed!`
- `py -m ruff check --select S`: S101 only (pytest `assert`). The two edited test files already had many S101 hits before
  this row. `--select S --ignore S101`: `All checks passed!`
- `py -m pyright --pythonpath ...`: `0 errors, 0 warnings, 0 informations`
- import sanity (`from wired import diagnose`): `import ok`
- `audit/tools/isolation.py`: `violations: 1` (`test_t_aud_775_d8.py:5 comlab -> dtclab.schemas.vocabulary`, from the
  R2 mandate, see finding 1). This is inside the skill's "4 or fewer" gate.
- Anti-orphan: no new name was added. Two members were removed, and the R1 grep showed no production reader.
- `audit/tools/baseline.sh`: NOT RUN. The task's Verification does not name it. Steps 3 and 5 cover every suite that
  covers a touched file.

Verdict: CLEAN-WITH-FINDINGS (3 soft findings, in `T-AUD-903.blocker.json`).

## CODE REVIEW

- Scope: every changed line traces to R1, R2 or R3. The `VVT_HISTORY` line is unchanged. No other enum comment changed.
- Contracts: no payload field was added.
- Provenance: no new numeric literal at a boundary. The count 17 is the value of DTCLab's enum, and the new test checks it.
- Boundaries: the new test imports `dtclab` from `labs/comlab` (finding 1, soft, mandated by R2).
- Tests: no network. The decisive test was red on BASE and is green after R1.
- Craft: the rewritten docstring names the current source path (`labs/dtclab/dtclab/schemas/vocabulary.py`). The old
  one named `DTCLab/code/...`, which does not exist in this clone.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, implement, verify | 2026-12-15T23:29:43Z | 2026-12-15T23:37:11Z | 7 | ABSENT |

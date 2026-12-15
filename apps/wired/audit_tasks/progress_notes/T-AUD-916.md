# T-AUD-916 progress note

Task: `apps/wired/audit_tasks/T-AUD-916_logic_fix_dtc_severity_reserved_note_916(1).md` (T-AUD-779 D7).

## Baseline

- First action: `git status --porcelain` showed ` M labs/comlab/comlab/schemas/ingestion.py` and `??` notes of
  T-AUD-906, 907, 910 (parallel rows; not touched). Branch `audit-T-AUD-fixes-20261211`. `BASE` = `dc7cfb38`.
- Preconditions: `checked`, no `MISSING`.
- Reader grep `grep -rn DTCSeverityClass labs apps --include=*.py`: only the declarations, the COMLab twin and
  re-export (`labs/comlab/comlab/schemas/{vocabulary,__init__}.py`) and the two drift tests
  (`labs/comlab/tests/unit/test_vocabulary.py:47`, `labs/dtclab/tests/unit/test_vocabulary.py:23`). No production
  reader.
- Verification step 1 on `BASE` (without the new test, `--ignore=tests/unit/test_t_aud_779_d7.py`): `616 passed in 9.70s`.
- Red gate on `BASE` (new test present, no fix): `1 failed, 617 passed`. Failure line:
  `E AssertionError: assert 'reserved contract surface' in 'DTC severity tier per SAE J2012 §6.\n\nSource: DTC_VOCABULARY.md §5.\n'`

## Readiness

- (a) Starting state matches: branch and preconditions as stated; the only status lines are parallel-row files.
- (b) The decisive test `test_severity_class_doc_carries_reserved_note` fails on `BASE` because the docstring lacks
  "reserved contract surface" (the R1 reason). The guard `test_state_doc_keeps_reserved_note` passes on `BASE`.
- (c) Expected value derived independently from `DTCState.__doc__` (`vocabulary.py:55-62`): the phrases
  "reserved contract surface" and "Not consumed by production code"; the test asserts both.
- (d) No contradiction. No production reader exists, so stop (b) of R1 does not fire.
- (e) Teach-back: add the reserved-surface note to the `DTCSeverityClass` docstring in the `DTCState` form, and a new
  unit test that asserts it. The decisive check is the new test failing on `BASE` and passing after, with the dtclab
  suite at 616 + 2 passed.

## Assumptions worked past

- The task says base `614 passed` at authoring; this host shows `616 passed` on `BASE` with no uncommitted dtclab
  change except this row's new test. Commits on the shared branch after authoring added 2 tests. I use 616 as the base.
  SOFT; reviewer can check with the `--ignore` command above.
- Verification step 1 names `timeout -k 10 600`; the contract limit is 5 minutes. The suite runs in about 10 s, so I
  ran it with `timeout -k 10 290`. Output is otherwise the same command.

## VERIFICATION GATE

- Step 1 (after commit `f17f464b`): `618 passed in 7.94s` = base 616 + 2 NEW; no `failed` or `error`.
- Step 2 `git status --porcelain`: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-916.md` (this note, commit 2).
  No parallel-row line at that moment.
- Decisive test: fails on `BASE` (line above); passes after. Mutant (fix reverted by `git restore`, re-applied by
  `git apply`): `1 failed, 1 passed`.
- `py_compile` OK; `py -m ruff check` both files: `All checks passed!`; `ruff --select S`: 3 × S101 (`assert`)
  in the new test only, the same pattern as neighbours (`test_t_aud_694_tag_regex.py`: 9 × S101); vocabulary.py clean.
- pyright 1.1.410 on both files: `0 errors, 0 warnings, 0 informations` (exit 0).
- Import sanity: `from wired import diagnose` → `import ok`.
- COMLab twin unchanged: `labs/comlab/tests/unit/test_vocabulary.py` → `27 passed`.
- No R3 re-pin was needed.
- Probe T-AUD-779/D7: NOT RUN (out of Verification per R1; it counts references and stays REPRO).
- Verdict: CLEAN.

## CODE REVIEW

- Scope: diff of `vocabulary.py` is the docstring only (+3/-1); the new test file. No other path.
- Contracts / provenance / boundaries: no field, number or import added. Anti-orphan: no new name.
- Tests: no network; the decisive case is proved by the mutant.
- Findings: none.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
whole session | 2026-12-15T23:23:37Z | 2026-12-15T23:25:58Z | 2 | ABSENT

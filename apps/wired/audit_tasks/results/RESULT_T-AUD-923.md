# Result

## Status
completed

## Summary
`OBDEvidence` has a new field `absent_ok` (default `false`, GATING only). A missing PID satisfies an `absent_ok` row,
and the row never counts as evidence. NF-001 now gates on `ect_c lt 120.0` with `absent_ok`. At ECT 120 degC
(CRITICAL_OVERHEAT, OBD_VOCABULARY §23.1) NF-001 no longer fires. With ECT absent or at 90 degC it still scores. The
D3 probe now prints `NOREPRO D3`.

## Files changed
- `repo/labs/comlab/registry/schema_v2.py`: R1 field, docstring line, validator check (GATING only).
- `repo/labs/comlab/registry/integration_shim.py`: R2 `_check_obd_evidence` returns `ev.absent_ok` on a missing PID,
  docstring; R3 the two any-satisfied sites skip `absent_ok` rows (`_score_rule_raw` :1236, `_prune_attribution` :1298).
- `repo/labs/comlab/registry/rules/no_fault.json`: R4 row on NF-001.
- `repo/labs/comlab/registry/docs/SCHEMA_V2_SPEC.md`: R5 paragraph in §3.4.
- `repo/labs/comlab/registry/tests/test_t_aud_923_absent_ok.py`: NEW, tests (a)-(d), 5 cases.
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-923.md`, this RESULT.

## Commands executed
First action, Preconditions and the four Verification steps exactly as written (on BASE and after); the red-gate run
of the NEW test file on BASE code; `C:/4DApp/recheck/t923_mutant.py` (4 mutants); `pytest --collect-only` diff of
BASE against after; `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...`
on the 3 touched .py files; the deployed-layout import; `audit/tools/isolation.py`. Full outputs are in the note.

## Validation evidence
- Step 1: BASE `REPRO D3 ECT 120 degC, MIL only -> NF-001 0.93 ...`; after `NOREPRO D3`.
- Step 2: BASE `b414d642` `1198 passed, 5 skipped`; Cowork's inline commits `d52f2afa`..`a4934254` landed on the
  branch during the session and added 50 tests (1248 on `a4934254`); after `1253 passed, 5 skipped in 11.03s`; no
  failed, no error. The collected-ID diff against `a4934254` shows only the 5 NEW cases.
- Step 3: BASE `296 passed in 55.21s`; after `296 passed in 46.05s`.
- Step 4: after the commits, `git status --porcelain` is empty.
- Previous decisive failure absent: NF-001 scored 0.93 at ECT 120 degC on BASE (test (a): `assert 0.93 is None`); now
  `_score_rule` returns `None`, and the probe no longer gets `no_fault`.
- R7 pins pass, files unchanged: `28 passed` across the three pin files and the NEW file.
- Mutants: revert R2 -> `test_b[ect_absent]` and `test_d` fail, (a) passes; remove R4 -> `test_a` fails; revert
  either R3 site -> `test_d` fails.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states above |
| 2 | MET | red-gate run on BASE code: `FAILED ...::test_a_nf001_blocked_at_critical_overheat` (`assert 0.93 is None`) |
| 3 | MET | `git show --stat` of `d307951b` and the note/RESULT commits: only paths in `### Files to touch ###` |

## Decisions the task did not specify
- R1 docstring: one line in the class docstring and the `Field` description.
- Test (d) adds a second `absent_ok` row (`rpm lt 400`) and checks three observations (both PIDs absent, one present,
  both present). It also asserts `_prune_attribution` returns `("missing_evidence", "no_evidence_satisfied")`, so the
  R3 prune site is tested.
- Cowork's 5 inline commits (`d52f2afa`..`a4934254`, ledger and T-AUD-874/876/881/882 code) landed on the task
  branch while I worked. My commits sit on top of them and touch only my paths. Criterion 3 is checked with
  `git show --stat` of my commits, not with `b414d642..HEAD`, which also holds Cowork's commits.
- The finish-line branch/log block is a third commit on the same two paths (the T-AUD-922 precedent), because a
  commit cannot contain its own sha.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action. No parallel-row file appeared.

## Rollback
`git -C C:/4DApp/repo revert <the commits below>` on the task branch, or `git restore --source=b414d642 <path>` per
path.

## Remaining risks or uncertainties
- pyright reports 1 pre-existing error at `integration_shim.py:1151` (the same error is at :1150 on BASE); not touched.
- `ruff --select S`: S101 `assert` in the NEW test file, the same as the neighbour tests.
- `audit/tools/baseline.sh`: NOT RUN (not in this task's Verification).
- Claim registers and wiki audit CSVs are not resynced (out of scope, Cowork).

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline b414d642..HEAD   (T-AUD-923 commits: d307951b, 17dc5413, and the commit that adds this block; the others are Cowork inline commits)
17dc5413 docs(T-AUD-923): progress note and result
d307951b fix(T-AUD-923): absent_ok OBD exclusion rows; NF-001 gates on ect_c lt 120 (T-AUD-776 D3)
a4934254 ledger: T-AUD-928 cell fix
a934d29a ledger: T-AUD-874 (partial) 876 done inline; T-AUD-928 registered (corpus regen, master CSV absent)
1433928a T-AUD-874 T-AUD-876: build_corpus splits dtcs on , | ; and drops a blank family unless it is an invalid-input case (T-AUD-777 D1, D3; Cowork inline)
24c077d4 ledger: T-AUD-881 882 909 done (Cowork inline, d52f2afa)
d52f2afa T-AUD-881 T-AUD-882: C9 counters reject bool; chemical_state must be a ChemicalSignature value (T-AUD-778 D5, D6; Cowork inline)
$ git status --porcelain   (after commit 2)
?? apps/wired/audit_tasks/progress_notes/T-AUD-921.md
```

The untracked `apps/wired/audit_tasks/progress_notes/T-AUD-921.md` belongs to the parallel row T-AUD-921; left alone.

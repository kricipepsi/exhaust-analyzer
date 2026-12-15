# Result

## Status
completed

## Summary
T-AUD-779 D6: the docstrings of GasLab `LambdaBand`, `GasBehavior` and `CatalystStatus` now have the DTCState-form
note ("reserved contract surface", "Not consumed by production code"). No member and no reader was added. A NEW
parametrised test checks the note on all three. It fails on BASE and passes after the fix. The probe `T-AUD-779/D6`
counts references only and stays REPRO, as R1 says (Cowork re-cuts it).

## Files changed
- `repo/labs/gaslab/gaslab/contracts.py`: the three docstrings only (+21/-3).
- `repo/labs/gaslab/tests/unit/test_t_aud_779_d6.py`: NEW (3 cases).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-915.md`: NEW.
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-915.md`: NEW.

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD`, giving branch
  `audit-T-AUD-fixes-20261211` and BASE `145aecdf`.
- Preconditions loop: `checked`.
- R1 grep: `grep -rn "LambdaBand\|GasBehavior\|CatalystStatus" labs apps --include=*.py`. Hits only in `contracts.py`,
  `gaslab/__init__.py` and `tests/unit/test_contracts.py` (a test). No production reader.
- Verification step 1 (BASE and after), step 2; red run of the NEW test on BASE; in-memory mutant; py_compile, ruff,
  ruff `--select S`, pyright.

## Validation evidence
- Step 1 BASE: `422 passed, 1 skipped, 4 deselected in 95.39s`. After: `425 passed, 1 skipped, 4 deselected in 65.00s`.
  No `failed` or `error`.
- Previous decisive failure gone: on BASE the NEW test gave `3 failed`, e.g.
  `AssertionError: assert 'reserved contract surface' in 'Discretised lambda regions.  Source: ``GAS_VOCABULARY §4``.'`.
  After the fix: 3 passed.
- Mutant (BASE `contracts.py` source exec'd in memory): `MUTANT LambdaBand False`, `GasBehavior False`,
  `CatalystStatus False`. Reverting R1 makes the decisive case fail.
- pyright: `0 errors, 0 warnings, 0 informations`. ruff: `All checks passed!`. ruff S: `contracts.py` clean. The test has
  2× S101 (`assert`), which is the suite norm (26 in `test_contracts.py`).
- Step 2 after commits: no line for this row's files. The lines left are parallel rows' files (named below).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `425 passed, 1 skipped, 4 deselected` (base + 3 NEW); step 2 shows no T-AUD-915 file |
| 2 | MET | BASE red run: `3 failed`, `assert 'reserved contract surface' in ...` (R1's reason); mutant prints False ×3 |
| 3 | MET | `git show --stat 5a68fa68`: only `contracts.py` and `test_t_aud_779_d6.py`; commit 2 has only the note and this RESULT; no R3 re-pin was needed |

## Decisions the task did not specify
- Note wording: I copied DTCState's sentences ("— reserved contract surface." heading suffix, "Not consumed by production
  code.  The enum is kept for future typed-API consumers.") and kept each `Source:` line. Reason: R1 says "the form
  `DTCState` uses".
- `CatalystStatus` keeps its existing "Internal-only in v1". Reason: R1 says "add", not "replace".
- The test checks both literals R1 names, not only "reserved contract surface" (R2's minimum). Reason: R1 names both,
  and the second literal costs nothing.
- DTCState is at `vocabulary.py:57-66`, not `:54-62`. The task says "near", so this is not a stop.

## Pre-existing changes preserved
Parallel-row files in `git status --porcelain` were left alone and not staged:
`apps/wired/wired/composition.py`, `audit/logic_20261213/probes/T-AUD-779/D5.py`,
`labs/comlab/comlab/schemas/ingestion.py`, `labs/comlab/comlab/schemas/vocabulary.py`,
`labs/comlab/registry/schema_v2.py`, `labs/comlab/registry/tests/test_charging_system_rules.py`,
`labs/comlab/registry/tests/test_schema_v2.py`, `labs/comlab/tests/fixtures/mock_obd_lab.py`,
`labs/comlab/tests/unit/test_fault_atlas_router.py`, `labs/comlab/tests/unit/test_symptom_prior.py`,
`labs/comlab/tests/unit/test_t_aud_718_bdd_orphans.py`, `labs/comlab/registry/tests/test_t_aud_775_d8.py`,
`labs/comlab/tests/unit/test_t_aud_778_d7.py`, and the T-AUD-903 and T-AUD-908 progress notes (and T-AUD-903's blocker).
At first action the only lines were T-AUD-914's obdlab files, which that row later committed.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 5a68fa68` on the task branch.

## Remaining risks or uncertainties
- Probe `T-AUD-779/D6` stays REPRO until Cowork re-cuts it (per R1, out of scope).
- Task-end gates 3, 5 and 7 (deployed import, `baseline.sh`, isolation) were NOT RUN: the task's Verification does not
  name them, and the change is docstring-only.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 145aecdf..HEAD   (at commit 1; other lines are parallel rows and Cowork on the shared branch)
5a68fa68 fix(T-AUD-915): mark GasLab LambdaBand, GasBehavior, CatalystStatus as reserved contract surface (T-AUD-779 D6)
68e61c33 audit: accept T-AUD-896 (inline)
01c868de docs(T-AUD-896): VINLab wiki 10.8 - unknown euro is None (wired UNKNOWN), not EURO_1 (T-AUD-678 D5); vinlab-wiki register resync
5b2443e1 docs(T-AUD-914): progress note and result
ae333352 audit: accept T-AUD-895 906 907
ce0a90c6 fix(T-AUD-914): remove orphan ObdEmissionsView from OBDLab (T-AUD-779 D5)
bed4fe1c audit: accept T-AUD-910 916
32af3fce audit: re-cut probes T-AUD-777/D5 and T-AUD-779/D7 to accept the area rows' alternative fixes (T-AUD-906, 916)
```
This row's commits: `5a68fa68` (code + test) and the `docs(T-AUD-915)` commit 2 (note + RESULT).

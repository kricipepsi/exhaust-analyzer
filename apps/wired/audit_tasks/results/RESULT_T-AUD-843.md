# Result

## Status
completed

## Summary
`PIDIngestionValidator` now rejects a float with a fractional part for `engine_rpm` and for misfire keys, misfire counts and LTFT cell keys. Before the fix, `engine_rpm` passed the validator and the other three were truncated by `int()`. The check is one helper, `_require_integral`, placed beside `_require_finite_number`. A whole float (`800.0`) is still accepted. Both probes now print NOREPRO.

## Files changed
- `labs/obdlab/obdlab/core/pid_ingestion_validator.py` (+15 lines: `_INTEGER_FIELDS`, `_require_integral`, and 4 call sites)
- `labs/obdlab/tests/test_t_aud_674_d10.py` (NEW: 4 decisive tests and 1 guard test)
- `apps/wired/audit_tasks/progress_notes/T-AUD-843.md` and this RESULT (commit 2)

## Commands executed
First action, Preconditions, Verification 1–5 on BASE and after the fix; red run and mutant run of the new test; py_compile, `py -m ruff check` (+ `--select S`), pyright 1.1.410, the deployed-layout import, `audit/tools/isolation.py`. The exact outputs are in the progress note.

## Validation evidence
- V1 `NOREPRO D10` (base `REPRO D10 ValidationError on engine_rpm=800.5 vs PIDValidationError`)
- V2 `NOREPRO D11` (base `REPRO D11 misfire={1: 2},ltft={0: -5.0} ...`)
- V3 `615 passed` (base `602 passed`). The 13 extra tests are 5 from this row, 5 from T-AUD-847 (committed `b3a6ec35`) and 3 from the parallel untracked `test_t_aud_674_d12.py`. With that file ignored the run gives `612 passed`. 0 failed, 0 errors.
- V4 `284 passed` (unchanged)
- Red on BASE: `4 failed, 1 passed`, each failure `DID NOT RAISE PIDValidationError`. Mutant (R1 reverted): `4 failed, 1 passed`. After the fix: `5 passed`.
- ruff clean; pyright `0 errors, 0 warnings, 0 informations`; `import ok`; isolation `violations: 0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | V1–V5 after-states above; V3/V4 have no failed or error lines |
| 2 | MET | Red run on BASE: 4 failed with `DID NOT RAISE PIDValidationError`; the guard passes on BASE |
| 3 | MET | `git show --stat c2b061ca` lists only the two R1/R2 paths. Commit 2 holds only the note and this RESULT. No R3 re-pin was needed |

## Decisions the task did not specify
- A whole float (`800.0`, key `1.0`, count `2.0`) is ACCEPTED. Triage S3.md:19 leaves this choice to the fix row. Pydantic lax `int` also accepts 800.0 and rejects 800.5, and `labs/comlab/tests/unit/test_router_spans.py:145,215` send `engine_rpm: 800.0`. The guard test pins this choice. Recorded as SOFT; to reverse it, change one condition in `_require_integral`.
- The integer-typed set is `{"engine_rpm"}`, the only bounds key that is `int` in `payload.py` (line 38). It is cited with a `# schema:` comment, because this is a type fact and not a domain number.
- String keys such as `"1"` (from JSON) still pass; `int("1.1")` was already rejected.
- The obdlab base count is the First-action value (602), not the authoring value (590), as the spec directs.

## Pre-existing changes preserved
I did not touch any parallel-row files. They appeared during this session on the shared branch: commits `b3a6ec35` (T-AUD-847) and `d4d84eae` (T-AUD-844); working-tree files `T-AUD-851_*.md`, `authoring/T-AUD-851.author.md`, `corrections/T-AUD-851_correction_1.md`, `progress_notes/T-AUD-844.*`, `progress_notes/T-AUD-847.md`; and earlier `sensor_signal_translator.py`, `trim_vector_aggregator.py` and `test_t_aud_674_d12.py`, which later rows committed or still hold.

## Rollback
`git -C C:/4DApp/repo revert <commit>` for the two T-AUD-843 commits, on `audit-T-AUD-fixes-20261211`. Do not reset, because the parallel rows' commits sit on top of BASE and are interleaved with these.

## Remaining risks or uncertainties
- A fractional numeric that is not a `float` subclass (`numpy.float32`, `Decimal`) used as a misfire key, a misfire count or an LTFT cell key is still truncated by `int()`. The probes and the task cover only Python `float`.
- `baseline.sh`: NOT RUN. The task does not name it, and parallel rows are editing the same tree.

## Branch and log
`git -C repo branch --show-current`: `audit-T-AUD-fixes-20261211`
`git -C repo log --oneline d7107e7f..HEAD` (before commit 2):
```
c2b061ca fix(T-AUD-843): PIDIngestionValidator rejects non-integral values for integer-typed inputs (T-AUD-674 D10, D11)
d4d84eae fix(T-AUD-844): reject bool and non-finite commanded_equivalence_ratio (T-AUD-674 D12)
b3a6ec35 fix(T-AUD-847): trim aggregator coerces bank 2 and rejects bool/NaN trims (T-AUD-674 D16)
```
Commit 2 (the note and this RESULT) follows on the same branch. Only `c2b061ca` and commit 2 belong to T-AUD-843.

## Time
2026-12-15T00:19:51Z → 2026-12-15T00:25:01Z, 5.2 min total (expected 20, stop rule 60). Context: ABSENT.

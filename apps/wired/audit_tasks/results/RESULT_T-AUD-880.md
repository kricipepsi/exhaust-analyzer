# Result

## Status
completed

## Summary
`DTCLabPayload._validate_dtc_list` now uses `compiled.fullmatch(code)` instead of `compiled.match(code)`
(`labs/comlab/comlab/schemas/ingestion.py:320`). `$` in `DTC_REGEX` no longer lets a final `\n` through, so
`"P0300\n"` raises `ValidationError` (CHARTER B6). The probe T-AUD-778/D4 goes from `REPRO` to `NOREPRO`. The new test
`labs/comlab/tests/test_t_aud_778_d4.py` is red on BASE and on the mutant, and green after the fix.

## Files changed
- `repo/labs/comlab/comlab/schemas/ingestion.py` (1 line, R1)
- `repo/labs/comlab/tests/test_t_aud_778_d4.py` (NEW, R2: decisive `"P0300\n"` raises; guard `"P0300"` validates)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-880.md` (NEW)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-880.md` (NEW)

No R3 re-pin.

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` -> empty, `audit-T-AUD-fixes-20261211`, `57c18af9` (BASE).
- Preconditions loop -> `checked`, no `MISSING`.
- Verification steps 1-4 on BASE and after (outputs below).
- New test on BASE; mutant run with `git stash push labs/comlab/comlab/schemas/ingestion.py` / `git stash pop`.
- Attribution run of the 3 failing NS tests with this row's fix stashed.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe`, import sanity, `audit/tools/isolation.py`.

## Validation evidence
| step | BASE | after |
|---|---|---|
| 1 probe | `REPRO D4 confirmed_dtcs=['P0300\n'] accepted vs ValidationError (...)` | `NOREPRO D4 'P0300\n' rejected` |
| 2 comlab | `1188 passed, 5 skipped` | `1 failed, 1193 passed, 5 skipped` |
| 3 wired | `284 passed` | `2 failed, 294 passed` |
| 4 status | empty | no line for this row's files; parallel rows' lines only |

The 3 failures are not this row's: `labs/comlab registry/tests/test_non_starter_rules.py::test_ns001_rpm_suggestive`,
`apps/wired tests/test_t_coma_3b_cranking_gas.py::test_real_003_flooded_names_ns002` and
`::test_case_007_no_fuel_names_ns001`. They test NS rules, and a parallel row has an uncommitted edit of
`labs/comlab/registry/rules/non_starter.json` (two `"tier": "SUGGESTIVE"` -> `"GATING"`, T-AUD-776 D9). With this row's
fix reverted they still fail (`1 failed`; `2 failed, 3 passed`). The extra passes (comlab +5 = 2 from this row + 3 others;
wired +10) come from parallel rows' new test files.

**Rerun at 2026-12-15T00:39:36Z, after commit 2.** The parallel `non_starter.json` edit is gone from the tree (the
T-AUD-873 row handed back) and T-AUD-853/855 are committed. Step 1 `NOREPRO D4 'P0300\n' rejected`; step 2
`1190 passed, 5 skipped` (= 1188 + this row's 2); step 3 `296 passed` (= 284 + 12 from the committed T-AUD-853/855
tests; this row changed no wired file); step 4 only untracked T-AUD-853/873 note, blocker and result files. All
steps clean.

Red gate on BASE: `FAILED tests/test_t_aud_778_d4.py::test_trailing_newline_rejected - Failed: DID NOT RAISE ValidationError`
(`1 failed, 1 passed`). Mutant: `1 failed, 1 passed`. After: both pass.

Static: py_compile OK; ruff `All checks passed!`; pyright `0 errors`; `from wired import diagnose` OK; isolation
`violations: 0`; ruff `--select S`: 1 S101 (pytest `assert` in the new test, same as existing tests).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | rerun 00:39:36Z: `NOREPRO D4`; `1190 passed, 5 skipped`; `296 passed`; step 4 has no line for this row's files |
| 2 | MET | BASE failure line `DID NOT RAISE ValidationError`; guard passes on BASE |
| 3 | MET | `git show --stat e5061b21`: only `ingestion.py` and `test_t_aud_778_d4.py`; commit 2 only the note and this RESULT |

## Decisions the task did not specify
- `fullmatch` over changing `$` to `\Z`: the triage row names both. `fullmatch` keeps the edit in `ingestion.py`; `DTC_REGEX` is in `vocabulary.py`, which is outside `### Files to touch ###`.
- Added one guard test (`"P0300"` validates) so the decisive test cannot pass for a wrong reason (for example a broken payload fixture).
- The 3 NS test failures are treated as the parallel row's, not as stop (b): they do not assert T-AUD-778 D4, and they fail with this row's fix reverted.

## Pre-existing changes preserved
Parallel rows' files, not touched or staged: `apps/ui/ui_payload.py`, `apps/wired/wired/composition.py`,
`labs/comlab/registry/rules/non_starter.json`, `apps/ui/tests/test_t_aud_677_d2.py`,
`apps/wired/audit_tasks/progress_notes/T-AUD-853.md`, `T-AUD-855.md`, `T-AUD-873.md`,
`apps/wired/tests/test_t_aud_676_d2.py`, `labs/comlab/registry/tests/test_t_aud_776_d9.py` (list as of the after-run;
other rows can change it). A parallel commit `6e947f55` (T-AUD-853) is on the branch between BASE and this row's commit.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> e5061b21` on `audit-T-AUD-fixes-20261211` (no reset: parallel commits share the branch).

## Remaining risks or uncertainties
- When the T-AUD-776 D9 `non_starter.json` change comes back, its row must reconcile the 3 NS tests named above.
- `bash audit/tools/baseline.sh`: NOT RUN (not in the task's Verification; parallel uncommitted edits make it non-attributable).
- Other `DTC_REGEX` users that call `.match` are outside this row; not checked.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 57c18af9..HEAD   (before commit 2)
e5061b21 fix(T-AUD-880): _validate_dtc_list uses fullmatch so a trailing newline is rejected (T-AUD-778 D4)
6e947f55 fix(T-AUD-853): S3 gate type-checks the three boolean C3/C9 OBD flags (T-AUD-676 D2)
```
Commit 2 (note + RESULT) follows; its sha is in `git log` on the branch.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| baseline, readiness, fix, verification | 2026-12-15T00:31:51Z | 2026-12-15T00:37:23Z | 5 | ABSENT |
| note, result, commit 2 | 2026-12-15T00:37:23Z | 2026-12-15T00:38:21Z | 0 (total 6) | ABSENT |

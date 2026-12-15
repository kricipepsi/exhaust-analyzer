# Result

## Status
completed. One soft spec finding remains: Verification step 1 cannot print `NOREPRO D2` (see Criteria 1).

## Summary
The Advanced expander in `apps/ui/app.py` now renders each field only when its channel is sent. The two
`pre_post_cat_*` deltas render under GASLab, and every other Advanced field renders under OBDLab. This is the split
that `build_diagnose_payload` uses. The NEW AppTest file `apps/ui/tests/test_t_aud_780_d2.py` checks GASLab-only,
OBDLab-only and both. The probe `T-AUD-780/D2.py` now ends in `KeyError: 'adv_stft_idle_pct'`. It calls
`number_input(key=...)` on the widget that the fix removes. A guarded throwaway copy prints `NOREPRO D2`. The
finding is recorded as SOFT UNSATISFIABLE in `progress_notes/T-AUD-883.blocker.json`.

## Files changed
- `apps/ui/app.py`: the R1 gate. `git diff -w` shows +8 lines; the rest is re-indentation.
- `apps/ui/tests/test_t_aud_780_d2.py`: NEW, 5 tests.
- `apps/wired/audit_tasks/progress_notes/T-AUD-883.md` and `T-AUD-883.blocker.json` (the header authorises the blocker record).
- `apps/wired/audit_tasks/results/RESULT_T-AUD-883.md`

## Commands executed
- First action and Preconditions: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `3c6739e7`, `checked`.
- Verification steps 1-3, on BASE and after the fix.
- `pytest -q tests/test_t_aud_780_d2.py` on BASE `app.py` (the red gate, which is also the mutant).
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...`, and the deployed-layout import.
- `C:/4DApp/recheck/T-AUD-883/D2_guarded.py`: a throwaway probe copy with one added guard.

## Validation evidence
- Step 1 base: `REPRO D2 widget adv_stft_idle_pct shown and set to 15.0, payload keys ['gas', 'overrides', 'triage', 'vin'] carry no stft_idle_pct ...`
- Step 1 after: `KeyError: 'adv_stft_idle_pct'`. The REPRO condition (a widget shown but its value not sent) is gone. The guarded copy prints `NOREPRO D2`.
- Step 2: base `160 passed in 19.78s`; after `165 passed in 20.83s`. No failed or error.
- Step 3: no line for this row's files after its commits. The lines for parallel rows were left alone: ` M labs/comlab/comlab/schemas/ingestion.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-879.md`, `?? labs/comlab/tests/test_t_aud_778_d1.py`.
- Red gate and mutant (BASE app.py): `2 failed, 3 passed`. The failures are `assert 'adv_stft_idle_pct' not in {...}` and `assert not {'adv_pre_post_cat_co_delta_pct', 'adv_pre_post_cat_hc_delta_ppm'}`.
- Static checks:
  - ruff: clean.
  - ruff S: two kinds of finding, both pre-existing. One is the S110 at `app.py:153`, which already exists on BASE. The other is S101 in the test, the suite's normal style.
  - pyright: 0 errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | NOT MET (step 1 only) | Steps 2 and 3 print their after-state. Step 1 prints `KeyError: 'adv_stft_idle_pct'`, not `NOREPRO D2`, because the probe cannot pass once the widget is absent (soft finding, blocker JSON). The guarded copy prints `NOREPRO D2`. |
| 2 | MET | The decisive NEW tests fail on BASE app.py for the R1 reason (failure lines above and in the note). |
| 3 | MET | `git show --stat 1bedc6e7` lists `apps/ui/app.py` and `apps/ui/tests/test_t_aud_780_d2.py` only. Commit 2 holds only the note, the blocker record and this RESULT. |

## Decisions the task did not specify
- The field-to-channel split comes from `ui_payload.py`. The gas channel takes the 2 `pre_post_cat_*` deltas. The OBD channel takes all the others, including the C9 readiness selectboxes and the `adv_clear_counters_unsupported` checkbox, because the payload sends both only under `obd_module`.
- Layout: the C3..C9 section headers hide with their fields when OBDLab is unticked. The C2 header and the expander caption stay, because C2 holds fields from both channels.
- The probe is not edited, because it is out of scope. Its output is reported as is, with the guarded copy as supporting evidence.
- Commits from the parallel row T-AUD-877 (`ee93ad55`, `890e9e60`, `1a605076`) landed on the branch between BASE and this row's commits.

## Pre-existing changes preserved
Parallel-row files are untouched: `labs/comlab/comlab/schemas/ingestion.py`, `apps/wired/audit_tasks/progress_notes/T-AUD-879.md`, `labs/comlab/tests/test_t_aud_778_d1.py`.

## Rollback
On `audit-T-AUD-fixes-20261211`, run `git revert` on this row's two commits: `1bedc6e7` and the docs commit after it.

## Remaining risks or uncertainties
- The probe `audit/logic_20261213/probes/T-AUD-780/D2.py` needs a guard for the absent widget. That file is Cowork's.
- No R3 re-pin was needed.

## Branch and log
`git branch --show-current`: `audit-T-AUD-fixes-20261211`

`git log --oneline 3c6739e7..HEAD`, taken before commit 2:
```
1bedc6e7 fix(T-AUD-883): gate Advanced expander fields on the channel they are sent under (T-AUD-780 D2)
1a605076 T-AUD-877 accepted
890e9e60 docs(T-AUD-877): progress note and RESULT
ee93ad55 fix(T-AUD-877): NEW- placeholder rows carry no named-fault expectation (T-AUD-777 D4)
```
Commits `1a605076`, `890e9e60` and `ee93ad55` belong to the parallel row T-AUD-877, not to this row. This row's docs commit (commit 2) comes after `1bedc6e7`.

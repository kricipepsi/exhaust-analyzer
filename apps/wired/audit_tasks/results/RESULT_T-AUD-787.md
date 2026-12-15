# Result

## Status
completed

## Summary
I triaged the 22 keys of logic-audit slice S6 into `audit/logic_20261213/triage/S6.md`: 17 FIX, 4 TWIN, 1 NOFIX. I ran
21 probes once: all 21 printed REPRO. T-AUD-774 D10 has no probe (area row `UNREPRODUCED`), so its probe cell is
`NOT RUN`. Verification step 1 prints `keys 22 rows 22 missing [] extra [] dupes 0`.

Branch and log (before commit 2, which adds this RESULT and the note):

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 54ce5999..HEAD
180fdc58 docs(T-AUD-787): triage logic-audit slice S6 (22 keys)
e6818953 T-AUD-786: accept (ledger)
4e844e31 docs(T-AUD-786): progress note and result
4548445a docs(T-AUD-786): logic triage slice S5 (25 keys: 19 FIX, 5 TWIN, 1 NOFIX)
0b141bbf T-AUD-785: accept (ledger)
b996492a docs(T-AUD-785): progress note and result
cc6110bb docs(T-AUD-785): triage logic baseline slice S4 (25 keys: 22 FIX, 3 TWIN)
```

Only `180fdc58` and commit 2 belong to this row. The other six are parallel rows (T-AUD-785, T-AUD-786) and Cowork's
ledger commits, made on the same branch after `BASE`.

## Files changed
- `repo/audit/logic_20261213/triage/S6.md` (CREATE, commit 1 `180fdc58`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-787.md` (CREATE, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-787.md` (CREATE, commit 2)

## Commands executed
- First action and Preconditions, exactly as written: they printed the clean state, branch, `54ce5999`, `22` and `checked`.
- Verification step 1, before (`FileNotFoundError`) and after (`keys 22 rows 22 ...`).
- 21 probes: `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/logic_20261213/probes/T-AUD-<area>/<D>.py`.
- Read-only `grep -n`/`sed -n` on the cited sources, and a rule scan over `labs/comlab/registry/rules/*.json` (84 rules).
- `git log --all -- <777 D6 inputs>`: empty.
- `git status --porcelain`, `git diff 54ce5999 --stat`.

## Validation evidence
```
keys 22 rows 22 missing [] extra [] dupes 0
```
Row shape: 22 rows, 8 cells each. Dispositions: FIX 17, TWIN 4, NOFIX 1. Every probe cell starts with REPRO or
NOT RUN. `git status --porcelain` after commit 1 showed only this row's note. The final status is checked after
commit 2 (see the chat report).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `keys 22 rows 22 missing [] extra [] dupes 0` |
| 2 | MET | The row-shape script printed `bad []`. Each row has FIX/TWIN/NOFIX and REPRO, or `NOT RUN` with its cause for 774 D10 (no probe exists) |
| 3 | MET for this row's commits | `git show --stat 180fdc58` lists only `audit/logic_20261213/triage/S6.md`; commit 2 holds only the note and this RESULT. The literal `git diff 54ce5999 --stat` also lists 7 paths that parallel rows T-AUD-785/786 and Cowork's ledger commits wrote on the same branch (Verification step 2 allows them): `PROGRESS.md`, `progress_notes/T-AUD-785.md`, `T-AUD-786.md`, `results/RESULT_T-AUD-785.md`, `RESULT_T-AUD-786.md`, `triage/S4.md`, `triage/S5.md` |

## Decisions the task did not specify
- **Probes that a correct fix cannot flip.** For 776 D10, D11, D12; 777 D5; 779 D5, D6, D7; 780 D1, the recommended fix
  removes the dead surface or adds the "reserved" note that the area row allows. The probe asks for a reader, widget
  or reachable row, so it stays REPRO (779 D5 raises `ImportError`). The pass line names a regression test, and these
  probes need a re-cut by Cowork (R5 forbids me to edit them). **Finding for Cowork.**
- **774 D10, no probe:** FIX the docstring. The pass line is a reviewer reading against `:92-151`, with no regression test.
- **776 D10 group:** a single-valued `chemistry_state` makes non-GATING chemistry rows on another state dead. I
  recommend removing the dead rows (tier 3, needs a ruling), with one invariant test over all rules. **Finding for
  Cowork:** CT-002 and LC-002 have the same dead row (`TIMING_RETARDED`), and the baseline has no key for them.
- **775 D5:** align CT-005 (and CT-006, which also holds `P0024` at `cam_timing.json:200`) to the cited range
  P0010-P0023. Keeping P0024/P0025 needs a research prompt and a wiki change first (R4).
- **777 D6 NOFIX:** the inputs were never tracked, so the probe's fix is impossible in the repo. The false
  "Idempotent" line rides with the 777 D5 edit.
- **779 D4:** make `model` `None` instead of `""`. Removing the field would crash the probe on `view.model`.
- **780 D1:** remove the dead key, not add a widget. FieldMap §6 says 6 fields, but GasLab computes `high_idle_lambda`
  itself. **Finding for Cowork:** FieldMap §6 (`apps/ui/4DLab_UI_FieldMap.md:326-333`) disagrees with the app. A
  spec change is its own decision.
- No area row was found wrong (R5 finding list: none).

## Pre-existing changes preserved
At the First action, `?? apps/wired/audit_tasks/progress_notes/T-AUD-785.md` (parallel row) was present. I did not
touch it; its row committed it later (`b996492a`).

## Rollback
`git -C repo revert <commit 2> 180fdc58` on `audit-T-AUD-fixes-20261211`. Both commits only add files.

## Remaining risks or uncertainties
- The eight probe re-cuts above: until Cowork re-cuts them, those FIX rows have no probe that can turn NOREPRO.
- The 776 D10 group and 780 D1 need a ruling before dispatch (tier 3 and a spec conflict).
- I checked the line numbers on `BASE`. Fixes from other slices (for example the T-AUD-672 D6 shim change) can move
  them before these rows are dispatched.

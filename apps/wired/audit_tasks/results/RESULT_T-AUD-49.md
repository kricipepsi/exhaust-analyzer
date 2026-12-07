# Result

## Status
completed

## Summary
Ruled the 186 RULE rows `CK0710`–`CK0898` of `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the
wiki registers (CW, W, then TW/OW/NW/SW/VW) and `wiki_claims_closing.csv`. Verdicts: `INTERNAL` 122, `CODE_ONLY` 26,
`MISMATCH` 24, `MATCH` 14. Only `wiki_claim`, `wiki_value`, `verdict` and `note` changed on those rows. The full ruling
table and the judgement calls are in `progress_notes/T-AUD-49.md`.

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (MODIFY: 186 rows)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-49.md` (CREATE)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-49.md` (CREATE)

## Commands executed
- First action and preconditions, verbatim: `fix/T-AUD-49`, empty porcelain, `186`; `checked`, no `MISSING`.
- Baseline step 1 before edits: `745`, `0`.
- Register search: a read-only helper outside the clone (`%TEMP%/aud49/q.py`) that greps the `quantity`, `value`,
  `unit`, `condition` columns of all seven registers and flags `FIX_` closing values; source read in
  `labs/comlab/comlab/config/global_fault_registry.json` and `labs/obdlab/graph/v1_baseline/OBDLab_KG_Wiki.md`.
- Write: `%TEMP%/aud49/rule.py` (Python `csv.DictReader`/`DictWriter`, `lineterminator='\n'`). A no-change round-trip of
  the base file was byte-identical before the write.
- `### Verification ###` steps 1 and 2, verbatim.

## Validation evidence
```
# step 1
559
0
# step 2
0
186
CK0710
CK0898
```
- Expected success: step 1 = P4 (559) then 0; step 2 = 0, P2 (186), `CK0710`, `CK0898`. Observed exactly.
- Previous decisive failure absent: 745 RULE errors at baseline, now 559 (all in the other slices); 0 non-RULE `ERROR`
  lines.
- Field check (Python, base `4ba3dde` vs working file): 186 rows changed; `claim_id`, `file`, `line`, `quantity`,
  `code_value`, `unit`, `condition`, `closing_status` unchanged on all of them.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `559` then `0` |
| 2 | MET | step 2 prints `0`, `186`, `CK0710`, `CK0898` |
| 3 | MET | `progress_notes/T-AUD-49.md` § Rulings: 186-row table (claim, code value, wiki claim, wiki value, verdict) and the count of each verdict |

## Decisions the task did not specify
- CF-004 gas rows (CK0711–CK0713) ruled against the CATALYST_OVERWHELMED fault signature (W0445–W0447), not the
  dead/poisoned-catalyst rows W0896–W0898. Reason: R3 says to search the fault name first. The W089x values are in the
  note.
- CK0714/CK0715 MISMATCH against OW0271. OBDLab files the dead-catalyst profile (downstream O2 mirrors 0.1–0.9 V) under
  CATALYST_NOT_LIGHTING_OFF. It is still the same quantity and the same physical fault.
- CK0734/CK0739 (`longft1 ≥ 5.0`) ruled MISMATCH against OW0259 `±5` (near-zero trims), not MATCH on the +5 end. The two
  bands touch only at that edge.
- OW0167 (SI negative trim `< −10 %`) used only where its decision tree names the fault: leaking injector (CK0820) and
  purge (CK0823). Generic rich-trim gates stay CODE_ONLY as in accepted slice 3 (CK0612, CK0622).
- OBDLab profile readings OW0304/OW0330 treated as stated values for MAP (CK0770, CK0779) → MISMATCH.
- CK0870/CK0897: the draft note `numbers differ` was a format artefact; `14-18` equals W0449 `[14, 18]` → MATCH.
- INTERNAL notes follow the slice 3 wording and add the zero-hit grep for `base_weight|bonus_on_dtc`.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the First action.

## Rollback
`git -C C:/4DApp/repo revert <commit>` on `fix/T-AUD-49`, or `git -C C:/4DApp/repo restore --source 4ba3dde -- apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv`.

## Remaining risks or uncertainties
- These rows depend on judgement and a reviewer may rule them differently: CK0714/CK0715 (OW0271 fault label),
  CK0734/CK0739 (edge-touch), CK0761/CK0762 (band edges against W0597/W0591), CK0770/CK0779 (OBDLab profile values),
  and CK0748/CK0751/CK0813 (paired with CW0103 as in slice 3). Each row's note holds the evidence needed to re-rule it.
- CK0856 (VVT_FAILURE HC 1000-3000) is CODE_ONLY. The same physical fault under CAM_TIMING_RETARDED_MAP (CK0788) is a
  MISMATCH against W0697.

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-49
$ git -C repo log --oneline 4ba3dde..HEAD
af2f2e2 docs(T-AUD-49): rule COMLab code-wiki slice 4 (CK0710-CK0898, 186 rows)
12abc31 T-AUD-49: author slice 4 of 7 (186 RULE rows)
(this RESULT is committed next, on the same branch)
```

# Result

## Status
completed

## Summary
OBDLab docs claim register slice 1: 241 rows OD0001-OD0241 appended to
`apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` for the 217 non-auto candidates of C0001-C0240
(PRD_OBDLab.md and HLD_OBDLab.md). 131 domain claims, 110 NON_DOMAIN. 22 claims are flagged `suspect`
(9 roots, 13 repeats). The checker prints P2:
`CLAIMS OK obdlab/docs range C0001-C0240 candidates 217 covered claims 241`.

## Files changed
- `repo/apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv` (APPEND, +241 lines, committed `0ffeddf7`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-37.md` (CREATE, uncommitted)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-37.md` (CREATE, uncommitted)

## Commands executed
- First action: `git branch --show-current` (`fix/T-AUD-37`), `git status --porcelain` (empty),
  `wc -l < …/obdlab_docs_claims.csv` (`1`). Preconditions loop: `checked`, no `MISSING`.
- Red check: `register.py check --lab obdlab --set docs --first C0001 --last C0240` → `CLAIMS FAIL 217 error(s)`,
  all `ERROR uncovered`.
- Reads: `wikiaudit/README.md` § claims.csv, `register.py` `check()`, candidates C0001-C0240, `obdlab_wiki_claims.csv`,
  targeted `grep` over the other wiki registers and `wikiaudit/claims.csv`, `codeaudit/claims_rest.csv` rows under
  `labs/obdlab/`, the `FIX_` rows of `wiki_claims_closing.csv`, `dtclab_docs_claims.csv` as the format example.
- Append: three `C:/4DApp/.venv/Scripts/python.exe -I -c` batches with `csv.DictWriter(lineterminator="\n")`.
- Verification steps 1 and 2 exactly as written in the task.
- `git add apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv`, then
  `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "audit(T-AUD-37): …"`.

## Validation evidence
Step 1:
```
classes ANALYSER_SPEC=3 DIAGNOSTIC_THRESHOLD=12 INTERNAL_PARAMETER=101 LEGAL_LIMIT=1 NON_DOMAIN=110 PHYSICAL_CONSTANT=14
suspect 22
CLAIMS OK obdlab/docs range C0001-C0240 candidates 217 covered claims 241
```
No `ERROR` line; the previous decisive failure (217 `ERROR uncovered`) is gone. Re-run after the commit: same output.

Step 2: `0 0`. `git status --porcelain` after commit: only `?? …/progress_notes/T-AUD-37.md` and
`?? …/results/RESULT_T-AUD-37.md`. CR bytes in the claims file: `0`.

Branch and log:
```
$ git -C repo branch --show-current
fix/T-AUD-37
$ git -C repo log --oneline c0f20c2c..HEAD
0ffeddf7 audit(T-AUD-37): OBDLab docs claim register C0001-C0240 (OD0001-OD0241)
```

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | step 1 prints `classes …`, `suspect 22`, then P2 with N = 241; no `ERROR` |
| 2 | MET | step 2 prints `0 0` |
| 3 | MET | note § Step 1 output, § Link counts (OW 36, other wiki 9, RK 7, suspect 22, unlinked 28 + 29 repeats of unlinked claims), § Suspect rows (22 rows) |

## Decisions the task did not specify
- R3 repeats point to the first OD claim of the same quantity and condition and copy its `suspect` (DTCLab pattern
  TD0070 -> TD0003), instead of linking the wiki id again.
- Payload-table range and sensor-bounds-table range of one field are one quantity (`<field> valid range`); both cite
  wiki §3.1. Bounds-table rows (C0090-C0101) are repeats of the payload-table rows (C0047-C0071).
- Section, list, step and gate indexes, PID numbers, DTC codes, task ids, versions, dates and digit-bearing enum names
  are not domain numbers. Package versions on C0043 (`Python ≥ 3.11` …) are NON_DOMAIN.
- Counts of fields, steps, branches, enum members and gates are `INTERNAL_PARAMETER` claims, as in the DTCLab register.
  `0` targets in HLD §NFR (C0231-C0233) are `INTERNAL_PARAMETER` claims; KR3 "Zero cross-lab imports" (C0018) has no
  digit and is NON_DOMAIN.
- `≈ X` in the wiki and `X` in the doc are the same value (OW0135, OW0143).
- Physics_Gate_4 `[-127, 127]` is split into a lower and an upper bound to match OW0038/OW0039.
- C0206 `throttle_pos ≥ 90 → WOT_ACTIVE`: OW states no number (wiki line 258 "throttle at wide-open"), so the next
  register with the quantity is TW0172 (TFT validity non-WOT throttle gate `< 80`): flagged. RK0002 (90) agrees with
  the doc but ranks after the wiki registers in R2.
- O2 normaliser 3-zone bands (C0189/C0190) are compared with the nearest wiki zone of the same name (OW0136 stoich
  approach, OW0142 rich); the wiki splits stoich into three zones.
- `wideband passthrough lambda window` (C0193) is left unlinked: OW0055 is the payload envelope (other condition) and
  RK0020/RK0021 are single bounds (R4).
- CW0084 (`o2_failure_mode enum size 7`) and CW0139 (`ObdLabDnaView field count 10`) are compared as the same named
  quantity even though their conditions read "OBDLab contract" and "Stage-A projection".

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the start.

## Rollback
On `fix/T-AUD-37`: `git -C C:/4DApp/repo revert 0ffeddf7` restores the header-only claims file. The note and the
RESULT are untracked.

## Remaining risks or uncertainties
- The checker enforces format, coverage and value-in-line, not the semantic links. The judgement calls above are the
  review surface; the most debatable are TW0172 (C0206), CW0084, CW0139 and the 3-zone band comparisons.
- 57 domain claims have no wiki or code link (28 first statements, 29 repeats): mostly document counts (31 fields,
  7 steps, 12 bounds fields, 8 gates) with no register row to compare.
- Time: precheck + readiness 3.6 min, implement + verify + commit 5.3 min, note + RESULT from 23:57:11Z (finish line
  in the note § Time). Context percentage: ABSENT (no meter in session).

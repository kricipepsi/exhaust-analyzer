# Result

## Status
completed

## Summary
Synced 318 crosscheck `line` cells to their claims (R1). `resync_register.py --apply` now updates the crosscheck
`line` of re-keyed claims for code registers and reports `crosscheck rows <n>` in its summary (R2).
`check_code_claims.py` now errors on a crosscheck row whose line differs from its claim (R3). New tests: 3 (R4).

## Files changed
- `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (230 cells), `crosscheck_obdlab.csv` (23), `crosscheck_vinlab.csv` (65)
- `apps/wired/audit_tasks/codeaudit/resync_register.py` (`render_csv`, `cell_span`, `sync_crosscheck`, call in `main`)
- `apps/wired/audit_tasks/codeaudit/check_code_claims.py` (`crosscheck_errors`, call in `main`)
- `apps/wired/audit_tasks/codeaudit/test_t_aud_362_crosscheck_lines.py` (new)
- `apps/wired/audit_tasks/progress_notes/T-AUD-362.md`, this file

## Commands executed
First action, Preconditions, Verification steps 1-4 (verbatim from the task); csv round-trip check; column-wise diff
vs BASE; red-gate pytest on BASE code; py_compile, `py -m ruff check`, `ruff --select S`, pyright; R3 on BASE
crosscheck copies in `C:/4DApp/recheck/T-AUD-362/`; `resync_register.py --register <r> --base HEAD` dry runs.
Details and outputs: progress note.

## Validation evidence
- step 1: `0` on all five files; comlab line lists `CK0313 CK0314 CK0315 CK0316 CK0317 CK0318 CK0319`.
- step 2: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- step 3: `3 passed`; on BASE code `2 failed` (AttributeError: helpers absent).
- step 4: empty after commit 3 (see below).
- Previous failure absent: BASE step 1 printed 230/23/65; R3 on BASE data reports 230/23/65 errors.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 output above |
| 2 | MET | step 2: four `CLAIMS OK` |
| 3 | MET | step 3 `3 passed`; BASE `2 failed` (note work log 1) |
| 4 | MET | `git diff e805dd59 --stat`: 318+/318-; column-wise: 318 `line` cells, 0 other cells |
| 5 | MET | `git -C C:/4DApp/repo status --porcelain` empty after commit 3 |

## Decisions the task did not specify
- Helpers taking the folder as an argument (`crosscheck_errors`, `sync_crosscheck`) so the tests use `tmp_path`.
- R3 message carries the `ERROR ` prefix like every other error of `check_code_claims.py`.
- R2 byte-preserving fallback (text replacement of the `line` cell) is implemented in the tool and tested, though
  all five files round-trip today; a third test covers it.
- Summary line suffix text: `crosscheck rows <n>`.

## Pre-existing changes preserved
none (tree clean at start). `codeaudit/__pycache__/` existed before and is ignored by git.

## Rollback
On `audit-T-AUD-362` only: `git -C C:/4DApp/repo revert 72a238e1 fef53963` (main untouched).

## Remaining risks or uncertainties
- P1 rows (out of scope, for Cowork's ruling): `CK0313 CK0314 CK0315 CK0316 CK0317 CK0318 CK0319` in
  `crosscheck_comlab.csv` have no claim in any `claims_*.csv`; per the task CK0315, CK0318, CK0319 are also not in
  `retired.csv`. Their `line` was left unchanged.
- Pre-existing tool findings: pyright `sys.stdout.reconfigure` on TextIO (resync_register.py, same at BASE); ruff S324/
  S603/S607 on unchanged lines.
- Fallback path supports rows whose first three cells sit on one text line.

## Branch and log
`git -C C:/4DApp/repo branch --show-current`: `audit-T-AUD-362`

`git -C C:/4DApp/repo log --oneline e805dd59..HEAD` before commit 3:
```
72a238e1 feat(T-AUD-362): resync keeps crosscheck line; claims check enforces it; tests
fef53963 data(T-AUD-362): sync crosscheck line to claims line (318 cells)
```
Commit 3 (`docs(T-AUD-362): progress note and RESULT`) adds the note and this file; step 4 is run after it.

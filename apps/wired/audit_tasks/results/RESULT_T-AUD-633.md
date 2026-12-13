# Result

## Status
completed

## Summary
New audit tool `labs/gaslab/audit_tasks/wikiaudit/calc/calc_check.py` groups the gas claims of the 8 registers
into 207 gas vectors. It parses each value into an interval (R3) and runs checks C1-C4 (R4) with overlap semantics,
using `burn`/`brett` imported by path from `CALC_T-AUD-624.py`. It writes `calc_check.csv`.
Result: `CALC OK vectors 207 PASS 121 FLAG 0 NOT_CALCULABLE 86 C1 45/0/162 C2 57/0/150 C3 67/0/140 C4 33/0/174
C1_CO2_RAISED 16` (per check: PASS/FLAG/-).

**FLAG count: 0.** No FLAG `reason` cells to list (R7, C9). The zero was checked: the closest C1 pass is V0023
(computed 0.941..0.987 vs stated 0.99..1.01, 0.027 inside the 0.03 tolerance), and the highest C2 lo sum is 15.1
(V0123) against 16.0. The FLAG paths are proven by the C2 and C3 unit tests. T-AUD-624 and T-AUD-629 had already
corrected the known wrong vectors (seal, coolant).

NOT_CALCULABLE 86: 79 `no check applies` (for example O2+HC+NOx with no lambda or CO2, or lambda near 1 with CO
only) and 7 unparsed free-text values (`→ 0`, `→ 1.0`, `≫ 1000`, `→< 0.99`, `low`, `≪ 0.95`, `toward 1.0`/`below 1`).
The progress note lists them by vector and claim id.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/calc/calc_check.py` (new)
- `repo/labs/gaslab/audit_tasks/wikiaudit/calc/test_calc_check.py` (new, 14 tests)
- `repo/labs/gaslab/audit_tasks/wikiaudit/calc/calc_check.csv` (new, 207 rows, UTF-8, LF)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-633.md` (pass 2 sections appended)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-633.blocker.json` (pass-1 record, unchanged, committed with the note)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-633.md` (this file)

## Commands executed
- First action and Preconditions (task text), at 2026-12-13T16:10:44Z.
- Red run: Verification step 1 on a docstring-only module → `ImportError: cannot import name 'build'`, `1 error`.
- Verification steps 1-4 (below). Negative control: one byte appended to the CSV → `check` prints `CALC FAIL
  calc_check.csv differs from rebuild at line 209 …` with exit 1; `run` restored it.
- `calc_check.py bogus` → `usage: calc_check.py run|check`, exit 2.
- `py_compile`; `py -m ruff check`; `py -m ruff check --select S calc_check.py`; `py -m pyright --pythonpath
  C:/4DApp/.venv/Scripts/python.exe calc_check.py test_calc_check.py` (1.1.410).

## Validation evidence
```
# 1.  14 passed in 0.29s
# 2.  CALC OK vectors 207 PASS 121 FLAG 0 NOT_CALCULABLE 86 C1 45/0/162 C2 57/0/150 C3 67/0/140 C4 33/0/174 C1_CO2_RAISED 16
# 3.  CALC OK vectors 207 PASS 121 FLAG 0 NOT_CALCULABLE 86 C1 45/0/162 C2 57/0/150 C3 67/0/140 C4 33/0/174 C1_CO2_RAISED 16
# 4.  (before commit 3) ?? progress_notes/T-AUD-633.blocker.json, ?? progress_notes/T-AUD-633.md — this row only
```
ruff: `All checks passed!`. ruff S on `calc_check.py`: clean. On the test file the only hits are S101 (pytest
`assert`), and it is clean with `--ignore S101`. pyright: `0 errors, 0 warnings, 0 informations`.
The previous decisive failure (F1: the coolant box with CO2 lo 0, where `brett` divides by zero) is gone. C4 raises
CO2 to 0.1 and the test pins computed `0.008..53.898`, C1 PASS, C2 PASS, C3 `-`, C4 `-`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | red run: ImportError at collection; green: `14 passed in 0.29s`, no `failed` |
| 2 | MET | `CALC OK vectors 207 …`; 207 ≥ 69 covered P1 groups + others; 121 + 0 + 86 = 207. The 41 uncovered P1 groups are 36 single multi-gas claims and the 5 groups listed in the note (C2) |
| 3 | MET | step 3 prints the same `CALC OK` line; check compares decoded bytes (C8), control fails on a 1-byte change |
| 4 | MET | 0 FLAG rows; 86 NOT_CALCULABLE rows, 0 with an empty reason (csv read-back one-liner) |

## Decisions the task did not specify
- NOx `≈ x` / bare tolerance is ±10 % and `> x` span is 500 ppm (same as HC). R3 names none, and NOx is not checked.
- C4 runs only when lambda_hi < 1 (the whole stated range is rich).
- An unparsed value makes every check `-`; the gas cells show the hull of the values that did parse.
- Final line format for C5: `C<n> PASS/FLAG/-` triples and `C1_CO2_RAISED k` appended after the R1 counts.
- `claim_ids` cell joins ids with a space; numbers are fixed 3 d.p. with trailing zeros trimmed.
- The pass-1 blocker JSON is committed with the note, so step 4 ends clean.
- Plan assumptions 2-7 and 9 (multi-gas skip, unit filter, hull, parser forms, clamp, `>` span, Δλ units) stand as approved.

## Pre-existing changes preserved
At start: ` M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (parallel row). I did not touch it. It was gone
from `git status` by the time of the gates (its owner committed or restored it).

## Rollback
`git -C C:/4DApp/repo revert <commits below>` on `audit-T-AUD-fixes-20261211`, or delete the `calc/` folder in a
new commit. No other file depends on it.

## Remaining risks or uncertainties
- C1 cannot flag a vector with a CO2 range down to 0.1 and a wide O2 range: the corner range covers any lambda (the
  coolant box gives 0.008..53.898). A tighter check is a later decision for Cowork.
- 79 vectors run no check (no lambda+CO2+O2, no CO+CO2, lambda in 0.98..1.02). A clean run says nothing about them.
- The parser is strict: 7 free-text values are NOT_CALCULABLE. A synonym list would cover them.
- Grouping per line can join claims of one line that describe different states under the same condition text.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline b80f9909..HEAD
d299faf3 docs(T-AUD-633): progress note and RESULT
d4a33cb6 data(T-AUD-633): calc_check.csv, 207 vectors PASS 121 FLAG 0 NOT_CALCULABLE 86
d8210c74 feat(T-AUD-633): calc_check.py gas-vector plausibility tool and R6 tests
0c2a38aa ledger: T-AUD-634 accept note; T-AUD-635 tier 3 with the measured specificity side effect
96b1ec9a ledger: T-AUD-634 done; T-AUD-635 rescoped (CK0460 code row), T-AUD-636 registered (CK0544)
1ca9b2d3 T-AUD-634: 26 comlab MISMATCH rows settled from mismatch_triage.csv: 21 TIER -> MATCH with note (joined), CK0129 re-paired to CW0185 MATCH, CK0484/0488 NOT_SAME -> INTERNAL, CK0179/0208 ROUND -> MATCH; facts OPEN 0, CONTRADICTED 0
b48e109e ledger: T-AUD-630 done (split), T-AUD-634/635 registered
05363f1d T-AUD-630: comlab crosscheck 17 stale cells refreshed from the registers (stale rows 0); verdicts re-read, all hold
```
All on `audit-T-AUD-fixes-20261211`; a fourth commit adds only this section. No push.

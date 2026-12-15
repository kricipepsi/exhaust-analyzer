# Result

## Status
completed

## Summary
`repo/apps/wired/audit_tasks/testcsv_v7/SPEC.md` specifies the v7 petrol test CSV in six sections, in this order:
(a) columns: all 69 v6 columns kept, none renamed or dropped, six added, each with a named consumer;
(b) the expected-value rule: never from engine output, and an engine disagreement is a finding;
(c) 26 rulings that can move a v6 expected field, each with its trigger on the v6 columns, plus the global rows and
the rows read and not listed;
(d) the per-case table, 274 lines, generated;
(e) 18 slices of 26-28 cases (10 for the v6 cases, 8 for the 215 candidates), each written as a proposed ledger row;
(f) 25 source rows with a trust class, 215 candidate additions and 23 dropped cases with reasons.
`gen_case_table.py` (stdlib, run with `-I`) prints the (d) table from the v6 path.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/SPEC.md` (CREATE; commits `309b06ef`, `6edd180c`)
- `repo/apps/wired/audit_tasks/testcsv_v7/gen_case_table.py` (CREATE; commits `309b06ef`, `6edd180c`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-936.md` (CREATE; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-936.md` (CREATE; commit 2)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` (`audit-T-AUD-fixes-20261211`),
  `git rev-parse --short HEAD` (`226982af` = BASE). Preconditions: `checked`, no MISSING or EXISTS.
- Read: the three format scripts of R1; the ledger rows named in R3, plus all 87 `done` rows dated 2026-12-11 or later
  (by a venv python one-liner); the scans of R5; the case ids and titles of each source, by grep and venv python
  scripts (no full-text reads of the large files).
- `$PY -I gen_case_table.py D:/4DLab/TestSuite/cases_petrol_master_v6.csv` (rc 0; 276 table lines).
- The SPEC fill steps: venv python stdin scripts that read the D: sources and write only SPEC.md.
- Lint: `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...` (1.1.410).
- The five Verification steps, after commit `6edd180c`.

## Validation evidence
- Step 1: `6` (base: `grep: .../SPEC.md: No such file or directory`).
- Step 2: `276`.
- Step 3: `missing_or_dup 0 []`.
- Step 4: `rulings-checked` alone.
- Step 5: before commit 2, only `?? apps/wired/audit_tasks/progress_notes/T-AUD-936.md` (plus this RESULT). After
  commit 2: see the final status below.
- The (d) table in SPEC.md is the same as the generator output, line for line (`spec==gen True`).
- Lint: ruff `All checks passed!` (twice); pyright `0 errors, 0 warnings, 0 informations`.
- The previous decisive failure is gone: SPEC.md exists (step 1 no longer reports a missing file).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-5 print the after-states (above) |
| 2 | MET | `grep -n '^## ' SPEC.md`: (a) l.18, (b) l.39, (c) l.51, (d), (e), (f) in that order; step 1 = 6 |
| 3 | MET | `git show --stat 309b06ef 6edd180c` and commit 2: only the four paths of `### Files to touch ###` |

## Decisions the task did not specify
- "Touched" in (d) means a column trigger that marks a case for re-check by T-AUD-937. It is not a new expected value.
  Rulings with no column trigger are listed as global in (c) and are not repeated in (d).
- R3 search: I kept the `done` rows of 2026-12-11 or later whose change can move a v6 expected field. The rest are
  listed by group in (c) as "read and not listed". T-AUD-836 and T-AUD-845 were accepted during the row. I added
  them in a second commit (845 has its own trigger; 836 is folded into the 840 row).
- "In v6" for a source case: the same id (`_`→`-`) and the same fault, or a v6 row imported from the same document.
  Candidates get working ids (`LIB-*`, `VOL4-*`, `VOL3-*`, `GAS-*`, `NS-*`, `FF-*`, `GDM-*`, `FFDS-1`, or the source
  id) plus an overlap note that names the nearest v6 case.
- Scope: candidates from 2010-2020 eras are kept and flagged `basic`. Cold-start-diagnosis cases, non-petrol cases
  and non-engine cases are dropped with a reason.
- Trust class: uncited assistant text with no outside source (for example `NonStartCases.md`, `additionalcases1.md`)
  is classed `own-wiki-derived`, because it cannot be checked against a primary source.
- v7 adds `iat`, `o2_upstream_voltage`, `upstream_o2_type`, `source_path`, `source_trust` and `rulings`, each with
  a named consumer in (a). There are no renames and no drops.
- Slice files: `testcsv_v7/slices/S<nn>.md` and `S<nn>.csv` are proposed paths for the slice rows. Cowork can rename
  them when it registers the rows.

## Pre-existing changes preserved
The tree was clean at the start. Parallel rows committed on the same branch while this row ran: T-AUD-836
(`2a74939d`..`78ca54df`), T-AUD-845 (`db1deb49`..`9e6eca38`) and T-AUD-857 (`82de3d08`, `124c65db`, `a0d8bc68`,
`fb3aee65`). I did not touch, stage or rewrite them. My commits sit on top of them.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 6edd180c 309b06ef` on the task branch. Do not reset, because parallel commits
are interleaved. The commits add new files only, plus one in-place update of those files.

## Remaining risks or uncertainties
- `Vol5.md` does not exist in `casesextra/` (R5 says Vol1-8). This is recorded in (f) and in the note. It is a soft
  finding.
- The generator copies the code bounds (gas, lambda, OBD). If a bound changes in code, rerun and update the generator.
  T-AUD-937 must not treat the triggers as verdicts.
- The triggers are wide: 840 marks 241 of 274 cases and 845 marks 200 cases, because v6 has no IAT and `rpm` is blank
  on 227 rows. Under T-AUD-845, many v6 OBD frames are now rejected. T-AUD-937 must decide per case.
- The "in v6" and overlap mapping of the HTML cards is my judgement by title (recorded in (f)). The Vol7 one-line
  faults are read from the profile ids and the transition text.
- The citations in the "primary-cited" research reports are not verified (no live web). T-AUD-937 checks the one
  that each case relies on.

Branch and log (finish line, before commit 2):

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 226982af..HEAD   (this row's commits; the others are parallel rows, listed above)
6edd180c docs(T-AUD-936): add T-AUD-845 and T-AUD-836, accepted during the row, to the v7 spec rulings
309b06ef docs(T-AUD-936): test CSV v7 spec and per-case ruling table generator
```

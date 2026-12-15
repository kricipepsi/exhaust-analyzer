# T-AUD-936 — progress note (spec for test CSV v7)

## Baseline

- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `226982af`.
- Preconditions: `checked`, no `MISSING`, no `EXISTS`.
- Verification step 1 on base: `grep: apps/wired/audit_tasks/testcsv_v7/SPEC.md: No such file or directory`.
- v6 CSV: 274 data rows, 69 columns, first column `case_id` (`csv.DictReader`, venv python `-I`).

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-fixes-20261211`, `BASE 226982af`, the three
  format scripts and both D: paths exist, `testcsv_v7/` does not exist.
- (b) The gate fails for the intended reason: Verification step 1 reports no file (SPEC.md is absent); step 2 has no
  script to run.
- (c) Decisive expected value, derived independently: `csv.DictReader` gives 274 v6 rows with 274 distinct ids, so
  the (d) table has 274 data lines plus header and separator = 276 `| ` lines; the task also says 276.
- (d) No contradiction prevents implementation. Two soft findings are recorded below; none blocks.
- (e) Teach-back: I write SPEC.md with sections (a)-(f) for the v7 petrol test CSV, plus a stdlib script that prints
  the (d) per-case table (one line per v6 case, the rulings that touch it, the columns that may change). The decisive
  checks are 6 `## (` headings, 276 table lines from the script, every v6 id once in (d), and the ten named rulings
  present.

## Assumptions worked past

1. R5 names `casesextra/` "Vol1-8"; the folder holds Vol1, 2, 3, 4, 6, 7, 8 (no Vol5:
   `ls D:/4DLab/ARCHIVE/2026-06-06_v2restructure/casesextra/`). I use the seven files that exist and record the gap
   in (f). SOFT: the reviewer can see it and nothing is lost.
2. R3 asks for further `done` rows of 2026-12-11 or later "whose ruling changes a verdict, a confidence or an
   abstain". I read the 87 such rows (ledger date column >= 2026-12-11, status exactly `done`) and kept the rows
   whose change can move a v6 expected field (state, top fault, family, confidence bounds, input quality). Rows that
   only touch registers, docs, BDD text, UI payload types or lab-internal outputs with no v6 expected column are
   listed as excluded in (c), by group.
3. "Touched" in (d) is a column trigger, not a verdict: it marks a case for T-AUD-937 to re-check. Rulings with no
   column trigger (they act on every case) are marked `global` in (c) and are not repeated per line in (d).
4. Candidate additions get a proposed id `<source tag>-<n>` when the source has no id. The final ids are T-AUD-937's
   choice.
5. A source case is "already in v6" only when v6 holds the same id (after `_`→`-`) with the same fault, or the row
   was imported from that same document (additionalnewcases → `case_0xx`, additionalcases.cvs → `EXT-2xx`,
   additionalcases1 → `CASE-0xx`, Vol1 → `EXP-Nxxx`). Every other card is a candidate, with its nearest v6 id as an
   overlap note.
6. Scope "vehicle scope full (1990-2010) and basic": I read it as two tiers. Candidates from 2010-2020 era sections
   are kept and flagged `basic`; T-AUD-937 rules on them. Cold-start-diagnosis cases and non-petrol cases (diesel,
   LPG, CNG, E85, flex-fuel) are dropped with a reason, not slotted.
7. Parallel rows committed on this branch during the row (T-AUD-836, 845, 857; see RESULT). T-AUD-836 and T-AUD-845
   were accepted after my first ledger scan. 845 can move expected values (absent rpm/ECT/STFT/LTFT is rejected), so I
   added it to (c) and to the generator in a second commit; 836 joins the 840 row.
8. The `impl_guard` refuses scratch files under `C:/4DApp/recheck/`. I removed the one throwaway file I had made there
   by shell redirect (`recheck/scratch/t936_table.md`) and its empty folder, and ran the SPEC fill steps as stdin
   scripts whose only write is SPEC.md. The Bash wrapper rejected long stdin scripts (an "unexpected EOF" quote error)
   so the fill ran in five short steps.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `6edd180c`; `$PY` = `C:/4DApp/.venv/Scripts/python.exe`.

| step | expected after | observed |
|---|---|---|
| 1 `grep -c '^## (' SPEC.md` | `6` (base: no file) | `6` (base: `No such file or directory`) |
| 2 generator `\| grep -c '^\| '` | `276` | `276` |
| 3 ids in (d) | `missing_or_dup 0 []` | `missing_or_dup 0 []` |
| 4 ten rulings | `rulings-checked` alone | `rulings-checked` alone |
| 5 `git status --porcelain` | nothing for this row after its commits | before commit 2: only `?? progress_notes/T-AUD-936.md`; final state in RESULT |

Extra checks: the (d) table in SPEC.md equals the generator output line for line (`spec==gen True`, 276 lines).
Previous decisive failure absent: SPEC.md exists and the generator runs (rc 0); without an argument it prints usage
and exits 2.

Task-end gate (writing-4dapp-python-code) on `gen_case_table.py`: `py_compile` OK; `py -m ruff check` and
`--select S`: `All checks passed!`; pyright 1.1.410: `0 errors, 0 warnings, 0 informations`. Gates 3-7 (import
sanity, scoped suites, baseline, probes, isolation) are NOT RUN: the row adds a standalone stdlib script under
`audit_tasks/` that no lab or app imports, and changes no lab or app code. Gate 8: no new field, key or function is
read by app code; the script is read by SPEC.md (its output) and by T-AUD-937. Gate 10: see RESULT.

Verdict: CLEAN.

## CODE REVIEW

- Scope: commits `309b06ef` and `6edd180c` touch only `testcsv_v7/SPEC.md` and `testcsv_v7/gen_case_table.py`.
  No ledger, no `D:/` write, no engine run.
- Contracts / provenance: every numeric bound in the script carries its source (GasReading and GasLabPayload
  bounds, o2_normalizer `_LAMBDA_MIN/_MAX`, the T-AUD-812/931 volts range, T-AUD-799 75.0, OBD_VOCABULARY §23.1
  120, T-AUD-804 split). These are copies of the code bounds, for a document generator; if a bound moves, the
  generator must move with it (recorded as a risk).
- Boundaries: stdlib only (`csv`, `re`, `sys`, `collections.abc`, `pathlib`); no lab import.
- Craft: the triggers are deliberately wide (a mark for re-check, not a verdict). T-AUD-840 marks 241 of 274 cases
  and T-AUD-845 200, because v6 has no IAT and 227 cases have a blank `rpm`. No case is `none`.
- Finding (not fixed, out of scope): v6 `rpm` is blank on 227 rows while trims are present on many; under T-AUD-845
  such OBD frames are now rejected. T-AUD-937 must decide per case whether the OBD half is dropped or the PIDs
  are authored.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action, readiness | 2026-12-15T12:14:57Z | 2026-12-15T12:18:05Z | 3.1 | ABSENT (no context metric in this session) |
| implementation, verification, commits | 2026-12-15T12:18:05Z | 2026-12-15T12:30:44Z | 12.7 | ABSENT |
| total to finish line | 2026-12-15T12:14:57Z | 2026-12-15T12:30:44Z | 15.8 | ABSENT |

Durations from `date -u +%FT%TZ` reads, computed with the venv python. Stop rule 60 min not reached.

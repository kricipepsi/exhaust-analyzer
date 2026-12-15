# T-AUD-665 — findings recheck, slice D1 (progress note)

## Readiness
- (a) Starting state matches: First action at 2026-12-13T18:25:51Z printed only parallel-slice files in `git status`
  (T-AUD-661/662/664 notes, probes_C1, probes_C2_C4, probes_C5_C6), branch `audit-T-AUD-fixes-20261211`,
  `ERROR findings_D1.csv missing`, and `19`. Preconditions printed `checked` with no `MISSING`.
- (b) The checker fails for the intended reason: `check_slice.py D1` → `ERROR findings_D1.csv missing` (no csv yet).
- (c) Independently derived decisive value: `grep -cE "^\| (F-D1-[0-9]+) \|" audit/FINDINGS.md` → 19 rows, F-D1-1..19,
  severities 3 HIGH / 11 MEDIUM / 5 LOW. The checker's `SLICES["D1"]` = `("F-D1",)` with ROW_RE gives the same set.
- (d) No contradiction or missing decision prevents the work. The decisions the task leaves open are under
  `Assumptions worked past`.
- (e) Teach-back: write `audit/recheck_20261213/findings_D1.csv`, one row per F-D1 finding with a verdict from today's
  tree, plus one probe per finding under `probes_D1/`. The decisive check is `check_slice.py D1` printing
  `OK slice D1: 19 findings;`.

## Assumptions worked past
- A1. `audit/scratch/D1/wiki_citations.py` writes into the tracked `audit/scratch/D1/out/`. Running it as-is would
  write outside the scope of `### Files to touch ###`. The probes load the script and set its `OUT` to a temporary
  directory outside the clone. Its code is unchanged. Check: `git status --porcelain audit/scratch` is empty after each run.
- A2. On Windows the script's `relative_to(ROOT)` paths use `\`. Its own-lab-wiki tie-break
  (`startswith("labs/<lab>/wiki/")`) therefore never fires, which gives 19 `AMBIGUOUS` rows that the report had resolved.
  Only the rows of each finding are used, so this artefact does not change a verdict.
- A3. The old pytest probes `audit/scratch/D1/test_d1_probes.py` hard-code the wiki values of 2026-10.
  F-D1-4 and F-D1-5 were fixed by changing the wiki to match the code (T-AUD-252, T-AUD-89), so those old probes
  still fail on today's tree. The new probes compare the code with **today's** cited wiki text. The defect is the
  disagreement between code and citation; it is not about one particular value.
- A4. Population findings (F-D1-11, F-D1-15, F-D1-17, F-D1-18): if every group the finding names still
  reproduces, the verdict is `STILL_PRESENT`. If at least one named group is gone and the others remain, the verdict
  is `PARTLY`, and `note` names the gone groups and the count that remains.
- A5. `impl_guard` refused a Write to `C:/4DApp/recheck/T-AUD-665/gen_probes.py` because the path is not in Files to touch.
  I did not work around the guard: the probes were written straight into `probes_D1/`. Before that refusal, one Bash
  run had created `C:/4DApp/recheck/T-AUD-665/out/` (script TSVs, outside the clone). It is left in place for the
  reviewer to inspect or delete. The final probes use a `tempfile.TemporaryDirectory`.

## Work log
- The old pytest probes (`audit/scratch/D1/test_d1_probes.py`, 11 cases) gave 4 failed and 7 passed. f1, f2 and f6
  pass, so the code was fixed. f3 fails for the original reason. f4 and f5 fail only because the wiki moved to the
  code values (A3).
- The citation script was re-run with `OUT` redirected. `git status --porcelain audit/scratch` was empty after every run.
- I wrote 19 probes, one per finding. Each one prints `REPRODUCES` or `NOT REPRODUCED` plus the decisive values.
- The csv was written with Python `csv` (UTF-8, `\n`), header P1, rows in FINDINGS.md order.

## VERIFICATION GATE
- Step 1 `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py D1 | tail -3` printed
  `OK slice D1: 19 findings; FIXED 6, PARTLY 3, STILL_PRESENT 10` (run at 2026-12-13T19:02:12Z).
  The earlier failure, `ERROR findings_D1.csv missing`, no longer appears.
- Step 2 `git status --porcelain` printed my files `apps/wired/audit_tasks/progress_notes/T-AUD-665.md`,
  `audit/recheck_20261213/findings_D1.csv` and `audit/recheck_20261213/probes_D1/`. It also printed the parallel
  slice's `apps/wired/audit_tasks/progress_notes/T-AUD-666.md`, which I left untouched. The RESULT is added after this run.
- `py -m ruff check audit/recheck_20261213/probes_D1/` → `All checks passed!` (after `--fix` removed 10 unused imports
  from my own probes). `--select S` → `All checks passed!`.
- All 19 probes were re-run after the lint fix. Their verdict lines match the csv: 6 NOT REPRODUCED and 13 REPRODUCES.
  F-D1-11, 13 and 18 reproduce, but only in part.

## CODE REVIEW
- Scope: 19 read-only probe scripts and one csv. No product code, doc, ledger or FINDINGS.md edit (R6).
- A wrong FIXED would hide a live defect. The 6 FIXED rows each have a probe that reads today's cited wiki text and
  today's code value, plus a named commit (`git log -S`). F-D1-4 and F-D1-5 were fixed on the wiki side. The note
  column says so, and says that their 2026-10 probes still fail because of hard-coded values.
- Thin-evidence rows: F-D1-11, F-D1-13 and F-D1-18 are PARTLY, and each note names the part that remains.
- Known limitation: the script's Windows path artefact (A2). It changes the class labels on 19 rows, but no
  value-absent result.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → probes and csv | 2026-12-13T18:25:51Z | 2026-12-13T18:39:11Z | 13 | ABSENT |
| redispatch resume → note and RESULT | 2026-12-13T18:39:11Z | 2026-12-13T19:02:12Z | 23 | ABSENT |
| total | 2026-12-13T18:25:51Z | 2026-12-13T19:02:12Z | 36 | ABSENT |

The context percentage is ABSENT because the session does not expose it. The 60-minute stop rule was not reached.

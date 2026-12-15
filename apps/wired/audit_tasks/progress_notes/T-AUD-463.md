# T-AUD-463 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-463_dslice_463(2).md` (plan: NONE). Branch `audit-T-AUD-446`.

## Readiness

- (a) Starting state matches: `git branch --show-current` = `audit-T-AUD-446`; `git status --porcelain` lists only the
  parallel rows' files (T-AUD-460..462 notes and RULING_/QUESTIONS_ csvs); `dslice.py frame` printed P0 verbatim
  (`wrote RULING_T-AUD-463.csv (25 facts) and QUESTIONS_T-AUD-463.csv (header only)`). Preconditions printed `checked`, no `MISSING`.
- (b) The decisive test (`dslice.py check`) fails before filling for the intended reason: every verdict is empty and
  QUESTIONS has no rows.
- (c) Independently derived expected value: 25 rows framed (anchors W0460..W0567); P1 has the form
  `OK T-AUD-463: 25 facts, CONFIRMED=a PARTLY=b CONTRADICTED=c DESIGN_PARAMETER=d OPEN=e, questions=N`, a+..+e=25, N<=9.
- (d) No contradiction or missing decision: R1-R7 decide each choice; the `check` source (dslice.py:101-180) enforces
  the tier gates, verbatim quote, Qnn ids and the DESIGN_PARAMETER wiki-quote rule.
- (e) Teach-back: I fill the verdict/evidence columns of the 25 still-OPEN D19 facts (timing, O2-sensor bias,
  worn engine, air leak, cam/GDI/FPR faults) from searches of the main and delta corpora, and group the OPEN ones into
  Qnn questions. The decisive check is `dslice.py check T-AUD-463 ...` printing P1 with exit 0.

## Assumptions worked past

- Quotes are an exact substring of one source line (whitespace collapsed), as `dslice.py check` tests and as the
  sibling rows do; long lines are not copied whole.
- `CONTRADICTED` without a number (W0476, W0479): L0133 (tier C) states the opposite direction for the same quantity
  under the same condition (Si-glazed upstream zirconia sensor: minimum voltage rises, mixture runs lean). I read that
  as "a different value" under R3; the reviewer can downgrade to OPEN with Q03 from the recorded quote.
- W0482 (`e.g. λ_gas 0.86 vs λ_OBD 1.07`) is worded as an example but states a fault signature, so R3 forbids
  DESIGN_PARAMETER: ruled OPEN (Q03).
- W0544 triangle band: the only tier A-C hit (L0526) bounds CO + CO2, a different quantity, so OPEN, not PARTLY.
- The heredoc fill was split into three chunks because one long command was cut by the shell wrapper (bash
  "unexpected EOF"); each chunk read the CSV with `csv`, changed only the fill columns of its anchors, and wrote it back.
  A throwaway script under `C:/4DApp/recheck/` was refused by `impl_guard` (not in Files to touch), so none was written.

## Rulings (25 facts)

| anchor | verdict | local_id | basis |
|---|---|---|---|
| W0460 | OPEN Q01 | | no lambda for over-advanced timing |
| W0461-W0469 | OPEN Q02 | | no tailpipe values for retarded ignition; research says HC falls with retard (L0567, L0698, untiered) |
| W0473 | PARTLY | L0157 (C) | false lean signal → excessively rich; cause is an exhaust leak, not sensor bias |
| W0476 | CONTRADICTED | L0133 (C) | Si glaze raises the minimum voltage; wiki says stuck low 0.10-0.15 V |
| W0477 | PARTLY | L0133 (C) | sluggish switching; healthy ≥ 8 crossings / 10 s at 2500 rpm |
| W0479 | CONTRADICTED | L0133 (C) | Si-contaminated sensor → lean mixture; wiki says λ 0.86 rich |
| W0480-W0482 | OPEN Q03 | | no CO/HC/λ pair for Si poisoning |
| W0488 | PARTLY | L0158 (D) | CO2 below 12 % for a combustion problem |
| W0489 | OPEN Q04 | | no O2 for a worn engine |
| W0544 | OPEN Q05 | | only CO+CO2 < 15 % (L0526), a different sum |
| W0560 | OPEN Q06 | | no gas values for a flat cam |
| W0561 | PARTLY | L0714 (untiered) | IVD raise HC (PFI, transients) |
| W0562 | OPEN Q07 | | no idle vs 2500 rpm λ for GDI IVD |
| W0565 | PARTLY | L0122 (C) | ruptured FPR diaphragm listed as high-CO cause |
| W0567 | PARTLY | L0012 (C) | high negative fuel trim; FPR diaphragm listed as cause |

Tier X hits not used as evidence: L0010 (FPR trims -12 %/-11 %), L0152 (FPR CO > 6 %), L0150, L0156.

## VERIFICATION GATE

```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-463 C:/4DApp/external_research/backlog_20261210/D19_wiki_only.csv; echo "exit=$?"
OK T-AUD-463: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=2 DESIGN_PARAMETER=0 OPEN=17, questions=7
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-463.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-46{6,7,8}.md            (parallel rows)
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-463.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-46{6,7,8}.csv (parallel rows)
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-463.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-46{6,7,8}.csv    (parallel rows)
```
Step 1: P1, exit 0. The previous decisive failure (`FAIL QUESTIONS_T-AUD-463.csv: no question rows`, 25 `verdict ''`
lines) is absent. Step 2: only my four kinds of file plus the parallel rows' files.

## CODE REVIEW

No code changed. Data review: frame columns and row order unchanged (`check` compares them to the slice: no frame
FAIL); every non-OPEN quote was asserted as a substring of its source line before writing and re-checked by `check`;
no `local_id` is tier X or L0128; no quote holds 4D rule text; `find` calls per fact ≤ 6 (most 4-6).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + search + fill + verify | 2026-12-10T23:44:09Z | 2026-12-10T23:53:56Z | 9.8 (587 s, `date -d` arithmetic) | ABSENT |

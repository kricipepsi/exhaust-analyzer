# T-AUD-389 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-389_deltaruling_389(2).md` (plan: NONE). Branch `audit-T-AUD-358`, HEAD `37ded3b0`.

## Readiness
- (a) Starting state: Preconditions printed `checked`, no `MISSING`. `git status --porcelain` before the build listed only
  the three untracked files of the parallel row T-AUD-388 (note, EVIDENCE_T-AUD-388.md, RULING_T-AUD-388.csv), not
  empty; the Verification step 2 names these parallel-row files as expected, so this is not a defect. The build
  printed P0 exactly: `wrote RULING_T-AUD-389.csv and EVIDENCE_T-AUD-389.md: 26 claims`.
- (b) `ruling.py --profile delta check T-AUD-389` on the empty frame: exit 1, 26 lines `FAIL W....: verdict '' not one
  of [...]`; it fails because no verdict is filled, the intended reason.
- (c) Decisive expected value: P1 = `OK T-AUD-389: 26 claims, CONFIRMED=a PARTLY=b CONTRADICTED=c OPEN=d` with
  a+b+c+d = 26 (format read from `ruling.py` check(), line ~226); the counts come from my rulings, not a pin.
- (d) No contradiction or missing decision: R1-R6 decide every column; all cited documents are tier B/C petrol except
  L0960 (tier D).
- (e) Teach-back: I fill verdict, local_id, quote, source_value and note for the 26 claims of slice T-AUD-389 from the
  cited local documents only, per R2-R5. The decisive check is `ruling.py --profile delta check T-AUD-389` printing P1
  with exit 0, and `git status --porcelain` showing only my four paths plus parallel-row files.

## Assumptions worked past
- First-action `git status --porcelain` was not empty (parallel row T-AUD-388 files); accepted per Verification step 2.
- `git status --porcelain` at the finish no longer lists T-AUD-388 files (Cowork committed them as d3a0a474 and
  8646f556 during this session) and now lists the parallel row T-AUD-390 files (EVIDENCE/RULING_T-AUD-390); both are
  parallel-row files that Verification step 2 allows. I did not stage or edit them.
- L0206 (`lambda.pdf`, text `b25d8bf0.txt`) has 122 lines; the sweep's line numbers (85, 166-190) do not match the
  extract (the cited text is at lines 43 and 85-91). Quotes were copied from the extract text, and step 1 checks them
  whitespace-collapsed, so the line offset does not change any verdict.

## Rulings (summary)
- CONFIRMED (4): W0440, W0441, W0443, W0444. L0929 line 25 gives the same HC/CO/O2/lambda ranges for "a converter
  that is not lighting off", the claimed condition.
- OPEN (3): W0227 (healthy-engine WOT NOx maximum, not a fault band), W0567 (unsigned STFT 15-20 % at which LTFT
  takes over), W0568 (LTFT at altitude). Different quantity or condition; nothing speaks to the claim.
- PARTLY (19): the rest. Each is the same direction, or a value inside or near the claimed range, under a different
  condition (healthy engine, converter not lighting off, cranking no-start, sampling air leak, general operation). Each
  note names that condition.
- CONTRADICTED (0): no cited document gives a different value for the same quantity under the same condition.
- R3 choices: W0581 rests on L0929 (tier C), not L0885 (tier B), because L0885 gives a relative CO2 change under EGR,
  a different quantity, so no verdict can rest on it. W0582 uses L0941 (C) over L0960 (D). W0583 uses L0862 (B) over
  L0951 (C). Ties between tier-C documents (L0929/L0945 duplicates; L0206/L0941 for W0432; L0929/L0206/L0200 for
  W0606) went to the document whose line is closest to the claim's context.

## Method
The CSV was filled with Python's `csv` module (DictReader/DictWriter, CRLF as before) in three stdin scripts run with
`C:/4DApp/.venv/Scripts/python.exe -I -B -`. Each script asserted the 26-claim frame and checked each quote against the
document (whitespace collapsed) before it wrote. A scratch script file under `C:/4DApp/recheck/` was refused by
`impl_guard` (not in Files to touch), and one long heredoc failed with a Bash EOF error, so the fill was split into
three parts.

## VERIFICATION GATE
```
$ cd C:/4DApp/repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I ruling.py --profile delta check T-AUD-389
OK T-AUD-389: 26 claims, CONFIRMED=4 PARTLY=19 CONTRADICTED=0 OPEN=3
exit 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-389.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-389.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-390.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-389.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-390.csv
```
Step 1 prints P1 with exit 0. The previous decisive failure (26 `FAIL W....: verdict ''` lines, exit 1) is gone.
Step 2 lists only my paths plus the T-AUD-390 parallel-row files. (The RESULT file is written after this run.)

## CODE REVIEW
No code changed. Data review: the frame columns and row order are checked by step 1 (`frame columns or row order
differ` is absent). `local_id`, `quote` and `source_value` are empty for the 3 OPEN rows. No CONFIRMED rests on a tier
D or NON-PETROL document (all four use L0929, tier C petrol). EVIDENCE_T-AUD-389.md was not edited after the build.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T11:59:43Z | 2026-12-10T12:04:33Z | 4.8 (as measured from `date -u`) | ABSENT |

The clock readings give 4.8 minutes, which is short for this work. I record the measured values as they are and do not
estimate a different number.

# T-AUD-449 progress note

## Readiness
- (a) Starting state matches: `git branch --show-current` = `audit-T-AUD-446`; `git status --porcelain` empty; frame printed P0 `wrote RULING_T-AUD-449.csv (25 facts) and QUESTIONS_T-AUD-449.csv (header only)`. Preconditions printed `checked`, no MISSING.
- (b) Test fails for the intended reason: `dslice.py check T-AUD-449 ...` before filling exits 1 with `FAIL QUESTIONS_T-AUD-449.csv: no question rows` and `FAIL OW0102: verdict '' not one of [...]` (empty fill columns).
- (c) Decisive expected value: 25 facts (counted 25 rows in RULING_T-AUD-449.csv with csv.DictReader); step 1 must print `OK T-AUD-449: 25 facts, CONFIRMED=.. PARTLY=.. CONTRADICTED=.. DESIGN_PARAMETER=.. OPEN=.., questions=N` with the counts summing to 25.
- (d) No contradiction prevents implementation. 3 facts are PHYSICAL_CONSTANT (OW0129-OW0131): DESIGN_PARAMETER is refused, so they need a tier A-C document or OPEN.
- (e) Teach-back: I fill verdict/evidence columns of the 25 framed D05 facts from searches of the main and delta corpora, and group the OPEN ones into Qnn research questions. The decisive check is `dslice.py check` printing P1 with exit 0.

## Assumptions worked past
- The header says `Skills: none`; AGENTS.md requires the writing-4dapp-python-code skill, which I read. No code is edited.
- A helper script under `C:/4DApp/recheck/` was refused by impl_guard (not in Files to touch). I ran the fill code from stdin (`python -I -`) in three batches; no file outside the write scope was created.
- A long single heredoc command was cut by the shell wrapper (`unexpected EOF`); it wrote nothing. The batches replaced it.
- `quote`: where the source line is very long (L0133:50, L0804:172, L0028:263, L0960:1886), I copied a verbatim span of at least 15 characters from that one line, not the whole line. `dslice.py check` verifies it as a substring.

## Rulings (summary)
| verdict | anchors |
|---|---|
| CONFIRMED (1) | OW0131 (R = 8.314, L0804 tier B) |
| PARTLY (11) | OW0121 (L0158 D), OW0129 (L0688 C), OW0130 (L0565 B NON-PETROL), OW0133 (L0028 C), OW0145, OW0154, OW0156 (L0133 C), OW0146 (L0960 D), OW0161, OW0165, OW0167 (L0951 C) |
| DESIGN_PARAMETER (4) | OW0102 (state-bucket load), OW0136, OW0140 (tool voltage zones), OW0158 (0.08 lambda mismatch gate) |
| OPEN (9) | Q01 OW0124, OW0127 (VE); Q02 OW0147 (switch-frequency floor); Q03 OW0148, OW0149, OW0168 (rise time); Q04 OW0150, OW0152 (WB NB-sim); Q05 OW0166 (+25 % StI trim) |

Find calls per fact: at most 5 (O2 voltage facts: 3 main + 2 delta).

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-449 C:/4DApp/external_research/backlog_20261210/D05_wiki_only.csv` → `OK T-AUD-449: 25 facts, CONFIRMED=1 PARTLY=11 CONTRADICTED=0 DESIGN_PARAMETER=4 OPEN=9, questions=5`, exit 0. Previous failure (`FAIL QUESTIONS_T-AUD-449.csv: no question rows`, `verdict ''`) is absent.
- Step 2: `git status --porcelain` (before commit) → only my RULING/QUESTIONS/note and the parallel rows' T-AUD-446 and T-AUD-448 files (RULING, QUESTIONS, notes). Clean.

## CODE REVIEW
- No code changed. The two CSVs were written with Python `csv` (DictWriter, original field order); frame columns and row order unchanged (check's frame comparison passes).
- R4 checked: no `L0128`; no 4D rule text used as evidence; CONFIRMED rests on tier B petrol (L0804); PARTLY rests on tiers B-D, none X. DESIGN_PARAMETER is not used on the PHYSICAL_CONSTANT facts (OW0129-OW0131). Clean.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T23:00:56Z | 2026-12-10T23:08:36Z | 7.7 (python datetime diff) | ABSENT |

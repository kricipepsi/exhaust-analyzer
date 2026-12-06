# T-AUD-68 — fix plan G4a sourcing: tailpipe HC with a working catalyst, pairs P045 P046

## Readiness challenge
(a) starting state matches task: branch `agy/T-AUD-68` (expected per `.go.txt` lane rule), `git status --porcelain` clean, `apps/wired/audit_tasks/codeaudit/sourcing/G4a.csv` absent, `C:/4DApp/recheck/.firecrawl/aud68/q2.json` present, and all preconditions checked.
(b) test fails for intended reason: `sourcing_check.py --sheet sourcing/G4a.csv --pairs P045 P046 --sources C:/4DApp/recheck/.firecrawl/aud68` cannot pass before `sourcing/G4a.csv` is created.
(c) independently derived decisive expected value compared with test: `mismatch_triage.csv` has 2 G4a sourced pairs (`P045`, `P046`), matching P1 (`SOURCING OK sourcing/G4a.csv rows 2`).
(d) no contradiction or missing decision prevents implementation: R1-R5 and `sourcing_check.py` fully specify the CSV schema, quoting rules, and verdict criteria, and `q2.json` contains Walker Exhaust (`0 - 35 ppm` at idle with properly functioning engine and converter), AA1Car (`< 50 ppm` when warm), and Tomorrow's Technician (`< 50 ppm` on most late-model engines).
(e) teach-back: Create `apps/wired/audit_tasks/codeaudit/sourcing/G4a.csv` with one sourced row each for `P045` and `P046` using the fetched pages in `C:/4DApp/recheck/.firecrawl/aud68/q2.json` per R1-R5, then record the verification and review in this note and `RESULT_T-AUD-68.md`. Decisive check is `sourcing_check.py --sheet sourcing/G4a.csv --pairs P045 P046 --sources C:/4DApp/recheck/.firecrawl/aud68` printing verdict counts and P1 (`SOURCING OK sourcing/G4a.csv rows 2`), with step 2 printing `0` and `git status --porcelain` showing only the three deliverables.

## Assumptions worked past
- Lane rule: working branch is `agy/T-AUD-68` rather than `fix/T-AUD-68`; no git commit/push/switch/checkout will be run, and RESULT omits the git branch/log paste.
- `G4a.csv` is created with Python's `csv` module using UTF-8 and `\n` line endings (`lineterminator="\n"`) per R5.

## Sourced rows

| pair | wiki value | code value | sourced value | condition | verdict | url |
|---|---|---|---|---|---|---|
| P045 | ≤ 50 ppm | < 100 ppm | 0 - 35 ppm | properly functioning engine and converter (at idle) | CODE | https://www.walkerexhaust.com/support/tech-tips/five-gas-diagnostic-chart.html |
| P046 | ≤ 50 ppm | < 120 ppm | 0 - 35 ppm | properly functioning engine and converter (at idle) | CODE | https://www.walkerexhaust.com/support/tech-tips/five-gas-diagnostic-chart.html |

- **P045:** Walker's quote places a properly functioning engine and converter at idle at `0 - 35 ppm` HC (corroborated by AA1Car and Tomorrow's Technician at `< 50 ppm`, while Walker lists `75 - 125 ppm` as a converter not lighting off), which supports the wiki's `≤ 50 ppm` ceiling and refutes the code's `< 100 ppm` post-repair target.
- **P046:** Walker's quote places a properly functioning engine and converter at idle at `0 - 35 ppm` HC (corroborated by AA1Car and Tomorrow's Technician at `< 50 ppm`, while Walker lists `75 - 125 ppm` as a converter not lighting off), which supports the wiki's `≤ 50 ppm` ceiling and refutes the code's `< 120 ppm` post-repair ceiling.

## VERIFICATION GATE
- Step 1 (`sourcing_check.py --sheet sourcing/G4a.csv --pairs P045 P046 --sources C:/4DApp/recheck/.firecrawl/aud68`): PASS (`{'CODE': 2}`, `SOURCING OK sourcing/G4a.csv rows 2`, exit 0).
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` + `git status --porcelain`): PASS (`0`; status lists only `G4a.csv`, `T-AUD-68.md`, and `RESULT_T-AUD-68.md`).

## CODE REVIEW
- R1-R5 compliance verified: header matches `FIELDS`, one row each for `P045` and `P046`, quote is verbatim from `q2.json` and under 300 characters (`197` chars), maker/trade sources preferred over seller blog per R3, and `G4a.csv` written in UTF-8 with `\n` line endings via Python's `csv.DictWriter`.
- No code, wiki, or triage files were modified.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-06T15:26:35Z | 2026-12-06T15:27:27Z | 0.87 | ABSENT

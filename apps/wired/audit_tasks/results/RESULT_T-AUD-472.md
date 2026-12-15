# Result

## Status
completed

## Summary
Ruled the 25 still-OPEN facts of slice D28 (GAS_WIKI §7.19-§7.28 fault-signature bands in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:343-525`) from searches of both local corpora: PARTLY=7, OPEN=18, CONFIRMED/CONTRADICTED/DESIGN_PARAMETER=0. The 18 OPEN facts are grouped into 5 research questions (Q01 FPR/HPFP unmetered fuel, Q02 worn piston rings, Q03 oil-burning CO2, Q04 EGR stuck closed/open, Q05 saturated EVAP canister). Step 1 prints P1, exit 0.

## Files changed
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-472.csv` (created by First action, filled)
- `repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-472.csv` (created by First action, filled)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-472.md`
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-472.md`

## Commands executed
- Preconditions loop -> `checked`, no MISSING.
- First action -> `audit-T-AUD-446`, status listed only T-AUD-469..471 files, `wrote RULING_T-AUD-472.csv (25 facts) and QUESTIONS_T-AUD-472.csv (header only)` (P0).
- `corpus_grep.py find` (main and `--corpus $DELTA`) per fault family, regexes recorded per row in `searches`; `corpus_grep.py show` on L0124, L0010, L0122, L0157, L0158, L0720.
- Tier lookups: `grep -h "^L####," labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-*.csv`.
- Fill: `C:/4DApp/.venv/Scripts/python.exe -I -` heredocs using `csv.DictReader`/`DictWriter` (verdict-side columns only).
- Verification steps 1 and 2 (below).

## Validation evidence
- Step 1: `OK T-AUD-472: 25 facts, CONFIRMED=0 PARTLY=7 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=18, questions=5`, exit=0. Previous state (frame with 25 empty verdicts) no longer holds: 0 empty verdicts.
- Step 2 (before RESULT): `git status --porcelain` listed only my note/RULING/QUESTIONS and the T-AUD-473 note/RULING/QUESTIONS (parallel row).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 output above, exit 0 |
| 2 | MET (pending reviewer sample) | each PARTLY row cites one tier B-C document with a quote step 1 found verbatim; no tier X source carries a verdict; every `searches` cell is `main: ...; delta: ...` |
| 3 | MET | step 2 output above; see the commit note under Remaining risks |

## Decisions the task did not specify
- PARTLY only when the source names the fault (or its direct mechanism) and the quantity; general gas relations (L0158 "high CO goes with low O2", L0157 "higher CO tends to lower NOx") are near-miss evidence in `why_suspect`, and the fact stays OPEN.
- L0720 Table 6 row `14.5 0.61 1.026` read as the 700 rpm row (CO2 / O2 / lambda). The car is only suspected of leaking valve seals, so the four valve-seal facts are PARTLY.
- W1619 and W1652 rest on L0157 (tier C, no condition) rather than L0158 (tier D, idle-specific): higher tier chosen; L0158 named in the W1652 note.
- POA_SIGNATURE and the 20000 ppm / 15 % analyser-max edges not ruled DESIGN_PARAMETER: the wiki presents the bands as fault signatures (R3).
- FPR and GDI HPFP grouped in one question (Q01): the wiki states the same tailpipe for both.

## Pre-existing changes preserved
Parallel-row files (T-AUD-469..471, T-AUD-473) were not edited or staged by me.

## Rollback
`git -C C:/4DApp/repo revert` of my commits, or `git restore` of my four paths on `audit-T-AUD-446`. Note that `f2da37a9` also carries the T-AUD-473 RESULT edit (see below), so a revert of it needs that hunk kept.

## Remaining risks or uncertainties
- **Shared-index race:** my commit `f2da37a9` (`git add` of my three paths, then `git commit`) also took in `apps/wired/audit_tasks/results/RESULT_T-AUD-473.md` (+10/-1), which the T-AUD-473 implementer had staged in the shared index at that moment. Their content landed intact on the branch, and they committed `23c2687b` on top. I did not rewrite history (shared branch, later commits on top). My RESULT commit uses a pathspec (`git commit -- <path>`) so that nothing else can enter it.
- The L0720 evidence is one in-service car with a suspected (not confirmed) fault, from a paper tagged NON-PETROL.
- 18 of 25 facts are OPEN; Q01-Q05 carry them to the research prompt.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-446
$ git -C C:/4DApp/repo log --oneline 547d0a1c..HEAD   (547d0a1c = HEAD before my first commit; shared branch)
23c2687b audit(T-AUD-473): RESULT branch and log lines
f2da37a9 audit(T-AUD-472): rule D28 slice (25 facts: PARTLY=7 OPEN=18, 5 questions)
5ef703b1 ledger(T-AUD-471): accept; answer row T-AUD-504
5d570ec7 audit(T-AUD-471): apply D27 ruling to RULINGS.csv; FACTS rebuilt
339eece5 audit(T-AUD-473): rule D29 slice (11 facts: PARTLY=5 CONTRADICTED=1 OPEN=5, 2 questions)
```
Mine: `f2da37a9`, plus the RESULT commit that follows this file (`audit(T-AUD-472): RESULT`). All on `audit-T-AUD-446`.

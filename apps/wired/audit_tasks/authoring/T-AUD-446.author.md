# T-AUD-446 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-428 split into 29 wiki-only slices (D01 done inline by Cowork). Operator 2026-12-10 "pre-author tasks for
overnight loop - 20 - do not start loop tasks": rows T-AUD-446..465 (D02-D21) as implementer rows. Tier 2, Opus 5.5
medium headless (memory: tier 2 on Opus while agy is out). Pattern T-AUD-390 (accepted) plus the search step of
T-AUD-428 and DESIGN_PARAMETER.

### Verified context ###
1. observed: `t416_dump.py` on D02..D21 prints 25 still-OPEN facts per slice (Cowork run 2026-12-10, all 20 slices).
   NOT stop-on-difference if another row rules a shared fact first: record the count `frame` prints.
2. observed: `dslice.py frame T-AUD-999 D02_wiki_only.csv` printed `wrote RULING_T-AUD-999.csv (25 facts) and
   QUESTIONS_T-AUD-999.csv (header only)`; `check` refused an empty frame, a LEGAL_LIMIT DESIGN_PARAMETER, a PARTLY on
   tier X (L0921) and a missing fix_value, and passed a filled sample (`OK T-AUD-999: 25 facts, CONFIRMED=1 ...
   DESIGN_PARAMETER=1 OPEN=23, questions=1`); `apply` dry run printed `rulings 2 questions 1 open facts 23`. Test files
   removed; `git status --porcelain` empty after.
3. observed: `corpus_grep.py --corpus <delta_paths> find "0\.39 ?%" --max 5` -> `no hits`, exit 1 (the `--corpus`
   flag goes before `find`).
4. observed: only 183 register documents carry a tier (`source_tiers/TIERS_T-AUD-*.csv`); an untiered document
   supports PARTLY at most (fail-closed).
5. observed: `L0915`, `L0917`, `L0921` (db_export agent-memory notes) are tier X; T-AUD-428 and T-AUD-412 confirmed 7
   facts on them: registered as T-AUD-475.
6. HYPOTHESIS: 6 `find` calls per fact x 25 facts fits 35 min and under a third of the window (Haiku used 24k-62k
   tokens per 5 facts in T-AUD-428).

### Rulings and the tradeoff that lost ###
- Implementer rows writing per-row files, Cowork merging with `dslice.py apply`: lets the 20 rows run in parallel on
  one branch. Lost: Cowork inline per slice with Haiku subagents (T-AUD-428 method; one slice per Cowork turn, about
  5 % of the window each).
- `dslice.py` lives in git-ignored `recheck/scratch/` as Cowork's other slice tools do (`dslices.py`, `t428_apply.py`).
  Lost: an `ops/` tool with tests through a T-LOOP row (heavier for a 20-row campaign).
- CONFIRMED/CONTRADICTED only on tier A-C (A for LEGAL_LIMIT). Lost: T-AUD-390's rule, which let an untiered document
  confirm.
- DISPUTE noted for the operator: D02 CW0454 "OBD trim quantization step 0.39 %/bit (SAE J1979)"; Cowork knowledge
  gives (A-128)*100/128 = 0.78 %/bit for PIDs 06-09. Not seeded into the task (R3: documents only); the row searches
  it and, if no document settles it, it goes to the prompt.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `OK T-AUD-446: 25 facts, ...` after filling (rehearsed on T-AUD-999, item 2) |
| step 2 | DEFERRED | only the four Files to touch and the parallel rows' files |

### Exclusivity ###
Writes only RULING_/QUESTIONS_T-AUD-446.csv, its note and RESULT; T-AUD-447..465 write their own. Shared branch
`audit-T-AUD-446`: Cowork cuts it from `audit-T-GASA-59` and checks it out in `C:/4DApp/repo` before the first launch.

### Progress hook ###
T-AUD-446: wiki-only slice D02, 25 facts ruled or prompted.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

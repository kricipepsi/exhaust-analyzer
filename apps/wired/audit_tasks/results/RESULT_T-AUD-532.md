# Result

## Status
completed

## Summary
I wrote the survey `apps/wired/audit_tasks/surveys/T-AUD-532_brettschneider_full_equation.md` (commit `69e6a01e`).

Table A covers the 19 gaslab tests that fail under R1:
- 16 FIXTURE: the fixture was sized with the old λ, and a reading inside the wiki's own gas vector meets the wiki's λ
  window under R1.
- 2 CHEMISTRY: the misfire fixture HC 1500 / O2 4 %.
- 1 BOX: the wideband O2_SENSOR_BIASED_HIGH window [1.12, 1.18] cannot be reached inside its own §7.15 box under R1,
  where the maximum is 1.1098.

Table B covers the 14 corpus cases that Verification step 4 prints:
- 1 FIXTURE: era3_003's measured λ 0.93 is the old λ of its own gases.
- 9 OPEN: R1 only changes which wrong label wins; non-λ routes are missing.
- 4 OPEN (accept): the case moves toward its expected label. YAML-PDF_4G_04's source λ 1.1325 equals R1 to four
  places.

Table C lists 7 dimension-only movers that step 4 cannot see (see Remaining risks).

R3: for a stoichiometric engine with one dead cylinder, the derived exhaust is HC 6395 ppm (as hexane), CO 0,
CO2 11.51 %, O2 5.46 %. Its R1 λ is 1.0000 at K1 6e-4, so GAS_WIKI §4.3 holds exactly for an NDIR that reads all the
fuel carbon. It misses by +0.0054 only when the fuel Hcv (1.85) differs from the equation's (1.7261). If the NDIR
under-reads the fuel carbon by a fraction f, λ rises: f 0.5 gives 1.143.

R1 is reverted: step 5 prints `ok` and no line.

## Files changed
- `repo/apps/wired/audit_tasks/surveys/T-AUD-532_brettschneider_full_equation.md` (CREATE, commit 1 `69e6a01e`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-532.md` (CREATE, commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-532.md` (CREATE, commit 2)
- `repo/labs/gaslab/gaslab/brettschneider.py` and `contracts.py`: R1 applied and reverted three times with
  `patch_full.py`. Never committed. `git status --porcelain -- labs/gaslab/gaslab` is empty.

## Commands executed
- First action and Preconditions (verbatim): clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `a4faa473`,
  P0 at contracts.py:24, P1 at brettschneider.py:47, `checked`.
- Base corpus run → `BASE_RUN: 20261211_215809`.
- `patch_full.py` / `patch_full.py --revert` around: the step-2 suite, the patched corpus run `20261211_215923`, and
  one `pytest --tb=line` run that collected the 19 failure messages.
- In-memory probes, written to stdin with `python -I -`; nothing written to disk:
  - GASLab `chemical_state` per moved case, under both λ;
  - registry Δλ attribution through `registry.integration_shim`;
  - classify logging over the reachability and validators grids;
  - fixture checks through `classify` / `rank_candidates` with R1 swapped in.
- The full Verification block 1-6 (run 3 = `20261211_221348`).

## Validation evidence
- Step 1: `286 passed, 3 skipped, 4 deselected` (= P3).
- Step 2: `ok`, 19 `FAILED` lines, `19 failed, 267 passed, 3 skipped, 4 deselected` (= P2).
- Step 3: fault_family 86, fault_code 149, state 7, confidence 111, perception_gap 67, demotion_note_contains 5.
  Base: 85 / 149 / 7 / 112 / 75 / 5.
- Step 4: 14 case lines, `compared 314`. The same 14 in both patched runs.
- Step 5: `ok`, then no line. The previous decisive failure is absent: no `labs/gaslab/gaslab` line.
- Step 6 (before commit 2): only this row's two untracked files. After commit 2 it is expected to show no line for
  this row.
- Cross-check: the independent R1 implementation equals the patched `lambda_chem` to 1e-12 (era1_015, case_044,
  YAML-PDF_4G_04).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Table A has 19 rows, one per step-2 `FAILED` line. Table B has 14 rows, one per step-4 line. Each row has an R2 class. "OPEN (accept)" is OPEN with the reason stated; see Decisions. Column counts are uniform (awk NF check). |
| 2 | MET | BOX row #15 names GASWIKI-05 §7.15 (wideband Δλ 0.12–0.18, line 112) and the GAS_WIKI §7.15 box, with R1 λ range [1.0125, 1.1098] and O2 2.30 / 3.42 for λ 1.12 / 1.18. Each FIXTURE and CHEMISTRY row states its derivation: the solved channel and target λ, the wiki row it matches, or the R3 reading. |
| 3 | MET | Survey § R3: mole balance, a = 1.422775, numerator 21.835 = denominator 21.835, λ 1.0000. The miss is stated: 0.0000; +0.0054 at mismatched Hcv; f-dependence for an NDIR under-read. |
| 4 | MET | Step 5: `ok`, then no line for `labs/gaslab/gaslab/`. |

## Decisions the task did not specify
- **No class for improvements.** R2's classes do not cover a corpus move toward the expected label. I labelled
  those rows `OPEN (accept)`: none of the four classes fits, nothing is missing, and the resolution is to accept.
  Cowork can rename them.
- **FIXTURE vs BOX rule.** A code λ window that cites a wiki λ stays when a reading inside the wiki's own gas vector
  reaches it under R1. Only then is the fixture the thing that moves. The survey's wiki-vector table shows this
  holds for all six cam windows.
- **How fixtures were changed.** Fixture changes move one channel, usually O2, toward the window centre or the
  wiki's stated λ. CO2 moves by the same amount where the validity gate (CO + CO2 + O2 ≥ 14) applies.
- **Turbo-seal physics.** The fixture uses closed-loop physics: the upstream sensor holds stoichiometric, so the
  excess O2 matches the oil HC's demand and R1 λ = 1. This supports the wiki's stated λ 1.000 for that row.
- **R3 assumptions.** The ECU does not trim for the dead cylinder; the NDIR reads total fuel carbon as hexane; dry
  basis; air N2/O2 3.7733. The NDIR under-read is given as a function of f, because its real size has no local
  source.
- **Extra cases.** I added Table C (7 cases) beyond criterion 1's population; see Remaining risks.
- **Corpus data owner.** The `gas_lambda_measured` corrections for era3_003 and EXP-N026 are corpus data. They are
  listed with the owner left to Cowork.

## Pre-existing changes preserved
- At the start the tree was clean.
- During the session a parallel Cowork commit `29a2ef9d` (T-AUD-551 / T-AUD-552, 21:01 UTC) landed on this branch.
  It touches only `apps/wired/audit_tasks/PROGRESS.md`, `labs/gaslab/audit_tasks/wikiaudit/*.csv` and
  `labs/gaslab/wiki/04_inter_gas_grammar_validity_gates.md`: no code, ontology or tests. I left it alone. The
  Verification rerun after it reproduced every number.
- The corpus run folders are git-ignored and produce no status line.

## Rollback
- `git -C C:/4DApp/repo revert` of the two T-AUD-532 commits, or delete the three new markdown files on the task
  branch.
- No code to roll back: the R1 patch is already reverted (step 5).

## Remaining risks or uncertainties
- **Step 4's blind spot.** Step 4 compares `verdict.confidence`, which is `None` in all 314 records, so it cannot see
  confidence-only or gap-only moves. Table C lists the 7 such cases. Cowork may want step 4 to read
  `confidence_score` and `dimensions`.
- **Unchecked resolutions.** 7 fixture resolutions are computed only, not run through the code: #1, #2, #8 (valve
  pair), #12, #13, #14, #15. T-AUD-549 will run them.
- **Hcv 1.85.** If Cowork picks `contracts.Hcv` 1.85, `test_parametrised_lambda[lean_moderate]` drops to 1.1297
  < 1.13. That is one more FIXTURE row.
- **CASE-048.** Its base PASS rested on Δλ −0.050125 against a 0.05 gate. That case is knife-edge under any λ change.
- **NDIR under-read.** The size of the under-read (K1 as an NDIR → FID factor) is OPEN. It decides how far real
  misfire readings sit from λ 1.

Branch and log (before commit 2, which adds this file and the note):
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline a4faa473..HEAD
69e6a01e docs(T-AUD-532): survey of lambda_chem as the full Brettschneider equation
29a2ef9d T-AUD-551: rule answer 02 (29 anchors); T-AUD-552: revert the physically impossible O2-high edit on gaslab 04:145, cam MAP O2 ~0 DESIGN_PARAMETER   (parallel Cowork row, not this task)
```

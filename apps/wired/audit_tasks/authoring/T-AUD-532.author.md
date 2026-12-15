# T-AUD-532 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: ledger row T-AUD-532 and RULINGS.csv GK0008 (CONTRADICTED: HC term 6e-4 per ppm as n-hexane, OIML R 99 K1).
The row is the deferred design row T-GASA-F14 (difficulty 4-5 there), so it is split: 532 survey (this), 549 the code,
ontology and tests per the approved survey, 550 the docs. Tier 3 on Opus 5.5 medium headless.

### Verified context ###
1. `contracts.py:24` holds P0; `brettschneider.py` holds P1 (`grep -n`, base 194aed07).
2. Primary source: Directive 98/69/EC text in the library, `eudr-1998-69.md` lines 1291-1306 (`lib_search.py show`):
   the full equation, K1 "Conversion factor for NDIR measurement to FID measurement (provided by manufacturer)", Hcv
   1.7261, Ocv 0.0175, all in % vol. Bridge white paper (`research/answers/bridgewp.md` lines 25-31): Cfactor = carbon
   atoms per HC molecule, hexane 6, with HC in % vol, so 6e-4 per ppm. These confirm answer 11 416-Q03 (OIML K1 6e-4)
   locally, as the 2330 handoff asked.
3. Rehearsal, K1 0.0006 alone in the simplified form: `31 failed, 255 passed` (gaslab). Misfire fixture λ 1.33.
4. Rehearsal, R1 full equation (patch_full.py, Hcv 1.7261): P2 `19 failed, 267 passed, 3 skipped, 4 deselected`.
   List: `C:/4DApp/recheck/scratch/t532_rehearsal_full.txt`. The tree was restored (`git status` empty).
5. Corpus, R1 vs base (runs 20261211_215505 -> 20261211_215534): 14 of 314 cases moved: 2 FAIL->PASS, 1 PASS->FAIL,
   11 FAIL->FAIL with a family/confidence change. After-run counts: fault_family 86, fault_code 149, confidence 111.
6. Hand calc (Cowork, recheck one-off): misfire fixture HC 1500 CO 0.2 CO2 8 O2 4: old 1.013, full@6e-4 1.200;
   healthy idle (50, 0.1, 14.8, 0.3): 1.008 -> 1.009; lean (100, 0.05, 13, 2.5): 1.167 -> 1.128.
7. `patch_full.py` uses Hcv 1.7261 (the directive) when `hcv` is None; the corpus and test rehearsals ran at 1.7261.
   R1 asks for the 1.85 comparison on two fixtures only.

### Rulings and the tradeoff that lost ###
- Split survey / code / docs. Lost: one row (about 55 min, past the 40 min limit; F14 was scored 4-5).
- The survey is delegated, not done inline by Cowork. Lost: Cowork triages 19 tests (about 10 % of the context window).
- The survey runs at the directive Hcv 1.7261; 549 picks Hcv from the survey's two-fixture comparison. Lost: survey at
  1.85 (GK0006 CONFIRMED as a petrol range, but the directive fixes 1.7261 for the legal λ).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | `286 passed, 3 skipped, 4 deselected` (gaslab, 2026-12-11, after 48f2b34c) |
| step 2 | RAN | P2 with 19 FAILED lines (Verified context 4) |
| step 3 | RAN | counts block (Verified context 5) |
| step 4 | RAN | 14 moved lines then `compared 314` |
| step 5 | RAN | `ok`, no line |
| step 6 | DEFERRED | no line for this row's files |

### Exclusivity ###
Patches `brettschneider.py` and `contracts.py` at run time. No other gaslab-code row and no gaslab test run may run
while it runs (533, 534, 541, 543, 545 wait). Cowork's inline rows outside gaslab may run.

### Progress hook ###
T-AUD-532: survey of the full Brettschneider λ (K1 6e-4, Ocv 0.0175): 19 tests + 14 corpus cases triaged for 549.

### Cold read ###
skipped, plan-gated: the deliverable is a survey that Cowork reviews as a plan before 549.

### Correction history ###

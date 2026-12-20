# T-AUD-693 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-693 (F-C3-10/11/12). Re-tiered 3 -> 2: a removal with no caller. Lane gemini-4-neon-medium.
Survey: `recheck/scratch/preauth_20261219/survey_dtc_vin.md` §1 (HEAD 841ee862).

### Verified context ###
1. Probes on HEAD: F-C3-10 `report probe PASSED (defect not reproduced)` (mapper gate added by T-AUD-849); F-C3-11
   and F-C3-12 `FAILED (defect reproduces)`.
2. Non-test callers (grep in R2 over labs, apps): only ranking.py and family_map.py themselves; composition.py
   imports `DataFusionSanitizer` from dtclab, not the scorer.
3. dtclab internal grep: no module outside ranking.py and family_map.py imports either.
4. The four test modules collect 53 tests (`pytest --collect-only`); dtclab suite at 841ee862 `618 passed`.
5. Docs naming the scorer: labs/dtclab/docs/{ADR,BDD,DLD,DTC_VOCABULARY,HLD,LLD,PRD}_DTCLab.md and wiki 00, 10, 12
   (53 lines in PRD/HLD/LLD/BDD/ADR).

### Rulings and the tradeoff that lost ###
- Retire, not wire (Cowork). Lost: wire the scorer into COMLab (a second ranker beside the registry, with a family
  map that disagrees on 7 tags; new code for no measured gain). F-C3-10 is already fixed; F-C3-11 goes with the
  code. Docs split to T-AUD-1025 (strict split: own deliverable and pass line).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base hits only in the six files (fact 2, 3) |
| step 2 | RAN | `618 passed`; 618 - 53 = 565 (fact 4) |
| step 3 | RAN | `1332 passed, 5 skipped` |
| step 4 | RAN | `327 passed` |
| step 5 | DEFERRED | empty after the commits |

### Exclusivity ###
labs/dtclab only; disjoint from every other pre-authored row. T-AUD-1025 runs after.

### Progress hook ###
T-AUD-693: DTCLab Phase-2 scorer retired (no caller); F-C3-10 fixed by 849, F-C3-11/12 gone with the code.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)

# T-AUD-167 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-167 (split from T-AUD-163), survey `C:/4DApp/recheck/scratch/survey_T-AUD-163.md` §2-3, re-measured
on `fix/T-AUD-163` (471180d1). Tier 2: Opus 5.5 medium (operator overnight ruling), second-model review.

### Verified context ###
1. **P1** `flag_check.py` on `git show fix/T-AUD-163:` router + aggregator → `LEFT 43`; on the simulation
   (`recheck/T-AUD-167/after_sim.py`: R1 lines 265, 267-270, 272-277, 293, 295-298, 300-306 and the 30 unreferenced
   module assignments removed, 802 → 741 lines) → only `left aggregator-arg enable_delta` (R3 not simulated).
2. The 30 constants are the module-level names with no Load anywhere in the post-163 router (AST); none is in `__all__`.
3. ruff `--select F` on the simulation: 2 F401 (`ECUHardwareChecker` :23, `VEValidity` :34), both whole lines → step 5 `0`.
4. External uses (`git grep` labs/apps *.py): aggregator `enable_delta` :109, :129; ingestion.py comments (T-AUD-164);
   `test_ecu_hardware_checker.py` tests the checker class, not the router attribute. No test passes a deleted argument.
5. **P2** = T-AUD-163 after state, Cowork re-run: comlab 466, wired 193, ui 79.

### Rulings and the tradeoff that lost ###
- R5 folds in the T-AUD-163 second review's F1/F2 (orphan banners). Lost: a separate tier-1 row (a dispatch for 20 comment lines).
- Delete constants with no reader rather than keep them as "documentation of v1 tuning": they read as live numbers.
  Lost: keep them (no measured use; rule 3, minimum code).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | `LEFT 43` before (fact 1); SIMULATED router part → 1 left (the R3 aggregator arg) |
| step 2 | RAN | P2 before (fact 5); after DEFERRED: unchanged |
| step 3 | SIMULATED | 2 F401, removed by R4 → `All checks passed!` |
| step 4 | DEFERRED | `changed 0 of 314` after the edit |
| step 5 | SIMULATED | 0 (fact 3) |
| step 6 | RAN | before: 6 router lines (:222, :226, :444, :448, :452, :561) + test :425; after DEFERRED: no output |

### Exclusivity ###
Runs alone on `fix/T-AUD-167`, cut from the accepted T-AUD-163 tip.

### Progress hook ###
T-AUD-167: v1 retirement code 2b: delete 11 dead router args, 30 dead constants, aggregator enable_delta; LEFT 0.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

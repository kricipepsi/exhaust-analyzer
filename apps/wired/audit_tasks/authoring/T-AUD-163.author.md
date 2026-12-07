# T-AUD-163 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-163 (split from T-AUD-148), survey `C:/4DApp/recheck/scratch/survey_T-AUD-163.md`
(evidence-verifier, 23 DEAD / 3 LIVE / 2 UNCLEAR on `fix/T-AUD-161`), re-measured on `fix/T-AUD-148` (7753c074).
Tier 2 (bounded deletion, every name listed): Opus 5.5 medium (operator 2026-12-07 overnight: Opus for all tasks),
second-model review.

### Verified context ###
1. **P1** `dead_check.py` on `git show fix/T-AUD-148:<router>` → `DEAD 21`; on the simulated deletion
   (`recheck/T-AUD-163/after_sim.py`, AST ranges of the 21 names removed, 2188 → 848 lines) → `DEAD 0`.
2. ruff `--select F` on the simulation: 9 F401 (typing.Literal, dataclasses.dataclass, CompensatedRichResult and 6
   vocabulary enums), no F821: nothing left calls a deleted name.
3. Live and kept: `build_differential_siblings` (caller `lab_pipeline_aggregator.py:607`) → `_resolve_output_fault_family`,
   `self._kg`; `TriageVerdict` (annotation of `apply_catalyst_damage_override`).
4. Tests: `pytest --collect-only` of the 3 t_aud files + `TestOperatorEvaluator` + the 2 `generate_remediation` tests on
   `fix/T-AUD-148` → `44 tests collected`; P3 = 510 − 44 = 466. No test in `apps/` names a deleted symbol (`grep -rn`).
5. **P2** = T-AUD-148 measured after state: comlab 510, wired 193, ui 79 (Cowork re-run 2026-12-07).
6. `from typing import Any, Literal, TypedDict, cast` is one line (:17) → step 5 counts 1 added line; the vocabulary
   names are one per line (:36-41), `dataclass` and `CompensatedRichResult` are whole lines.
7. 30 module constants become unreferenced after the deletion (list in the session record); 4 are named only in
   `audit/scratch/` or `Vault/` copies. Left to T-AUD-167 (not detected by ruff).

### Rulings and the tradeoff that lost ###
- **Methods and helpers here; flags and constants in T-AUD-167.** Lost: one row (two pass lines: dead symbols vs dead
  arguments with their aggregator and test call sites).
- Delete the three t_aud_77/79/83 files: they pin v1 registry gate values through `evaluate_operator`; the v2 rules
  carry their own gates and tests. Lost: rewrite them against the v2 rule files (new tests, a different row's subject).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | `DEAD 21` before; `DEAD 0` on the simulation (fact 1) |
| step 2 | RAN | P2 before (fact 5); P3 DEFERRED: `466 passed`, `193 passed`, `79 passed` after R2 |
| step 3 | SIMULATED | 9 F401 on the simulation, removed by R3 → `All checks passed!` |
| step 4 | DEFERRED | `changed 0 of 314` after the edit (before.json self-delta `changed 0 of 314`, T-AUD-148) |
| step 5 | SIMULATED | 1 (fact 6) |

### Exclusivity ###
Runs alone on `fix/T-AUD-163`, cut from the accepted T-AUD-148 tip. T-AUD-167 edits the same router after it.

### Progress hook ###
T-AUD-163: v1 retirement code 2: delete 21 dead v1 router members and their 44 test cases; corpus 0 of 314.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

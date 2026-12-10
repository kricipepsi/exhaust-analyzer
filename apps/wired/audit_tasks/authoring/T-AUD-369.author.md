# T-AUD-369 — authoring sidecar (Windows Cowork, 2026-12-10, overnight)

Input: the T-AUD-367 survey (Q2: NORMAL_OPERATION fails healthy idle gas on CO min 0.1 and λ 0.995-1.005; Q3: 65 of
314 cases get TIMING_RETARDED). Tier 2, Opus 5.5 medium headless.

### Verified context ###
1. `gas_lab_ontology.yaml:93-102` NORMAL_OPERATION: `co: { min: 0.1, max: 0.3 }`, `lambda: { min: 0.995, max: 1.005 }`.
2. Register: `labs/gaslab/audit_tasks/wikiaudit/claims.csv` W1477 (line 98, `0.1 – 0.3`, fact F0273, CONFIRMED via the
   CK0535 ruling "a lower CO is never a fault") and W1481 (line 102, `0.995 – 1.005`, fact F1626, OPEN).
3. S009 (`sources/S009.md:232`): "the lambda value must be between 0.97 and 1.03".
4. Base `audit-T-AUD-367`: gaslab 280 passed, 2 skipped, 4 deselected; comlab 1001 passed, 5 skipped; apps/wired 200.

### Rulings and the tradeoff that lost ###
- R1 per the task file. Lost: CO min 0.05; λ 0.99-1.01 (no source).
- R3 pin change: the T-COMA-5 PIN test relied on healthy gas being called a fault; it gets a rich vector. Lost:
  keeping the healthy vector and expecting no_fault (would drop the PIN's purpose: a fault winner reports a fault).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | R1 applied on `audit-T-AUD-367`, then restored: gaslab `280 passed, 2 skipped, 4 deselected` |
| step 2 | SIMULATED | comlab `1001 passed, 5 skipped` |
| step 3 | SIMULATED | apps/wired `1 failed, 199 passed`: `test_t_coma_5_no_fault_winner.py::test_fault_winner_still_reports_a_fault` (`'no_fault' not in (...)`), the R3 pin |
| step 4 | SIMULATED | fault_family 96 -> 94, fault_code 175, state 10, confidence 132 -> 131 |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6, step 7 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 8 | DEFERRED | empty |

### Exclusivity ###
Edits the gaslab wiki register and the facts files: one register row at a time.

### Progress hook ###
T-AUD-369: GASLab NORMAL_OPERATION CO min 0 (operator ruling), λ 0.97-1.03 (S009); pin; corpus; W1477/W1481 re-keyed.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

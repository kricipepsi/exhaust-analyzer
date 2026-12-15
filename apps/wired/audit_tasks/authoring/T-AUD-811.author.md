# T-AUD-811 — authoring sidecar (Windows Cowork, 2026-12-14)

Input: ledger row T-AUD-811 (triage S1 of `repo/audit/logic_20261213/triage/S1.md`). Runs on the agy lane, Neon medium.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. payload.py `fuel_system_status: FuelSystemStatus` (required).
2. pid_ingestion_validator.py absent branch sets both keys to `FuelSystemStatus.CL`.
3. analytics_preconditions.py Gate 2: `from_wire(None)` != CL -> OPEN_LOOP; semantic checker returns False on None.
4. Wiki §9 line 395: closed loop needs `fuel_sys_status == "Closed_Loop"`, else OPEN_LOOP. DLD_OBDLab.md line 229 says "default CL when absent".
5. Probes on 7bcfb9cd: 674 D2 REPRO (CL, VALID, LC-001 vs OL NF-001); 779 D2 REPRO (ValidationError on None).
6. Baselines on 7bcfb9cd: obdlab `586 passed`; comlab `1145 passed, 5 skipped`; wired `282 passed`.
7. Rehearsal (scratch worktree, R1+R2): obdlab 586, comlab 1145, wired 282 passed; both probes NOREPRO. apps/ui `test_e2e_mw002_fixture` fails on the base already (T-AUD-918).

### Rulings and the tradeoff that lost ###
- None, not CL (wiki §9 wins over the DLD default, triage S1). Lost: keep CL and flag it; trims would still score as closed loop.
- The DLD line is fixed in this row (same behaviour). Lost: a separate doc row for one line.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the mandated edit applied in a scratch worktree of 7bcfb9cd (recheck/wt_batch1, removed), probe run with PYTHONPATH on that tree: NOREPRO; on base REPRO |
| step 2 | RAN | suite on base 7bcfb9cd (counts in Verified context); rehearsal count unchanged |
| step 3 | RAN | see Verified context |
| step 4 | DEFERRED | the after-state of the row's own edit |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits OBDLab payload, validator, DLD line. Parallel-safe with 801 and 806.

### Progress hook ###
T-AUD-811: absent fuel status None -> Gate 2 OPEN_LOOP; both probes NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

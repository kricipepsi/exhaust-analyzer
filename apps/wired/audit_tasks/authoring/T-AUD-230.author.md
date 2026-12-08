# T-AUD-230 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: split from T-AUD-228 (roots TW0343, TW0344). Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 1.

### Verified context ###
1. TW0343 `≤ 1.5`, TW0344 `> 1.5` (`labs/dtclab/wiki/07_catalyst_egr_evap.md:56`, suspect `RESOLVED T-AUD-73 (was <
   3.0)`). Ruling source: `repo/apps/wired/audit_tasks/progress_notes/T-AUD-72.md:4-5` (P041).
2. Line 462 of both vocabulary copies: `| 2500 RPM backpressure | < 3.0 psi | ≥ 3.0 psi |` (sed).
3. **P1** `SLICE FAIL open 4 of 4`; **P3** `GATES OK 19` (MEASURED).
4. Domain note: general shop guidance also cites < 3 psi at 2500 rpm; T-AUD-72 ruled 1.5 inside its cited bound.
   This row follows that standing ruling (drift guard) and does not re-open it.

### Rulings and the tradeoff that lost ###
- Fix the docs to the ruled wiki value. Lost: unlink as NOT_SAME (it is the same test and quantity).

### Gate rehearsal ###
Rehearsed on the local clone `C:/4DApp/recheck/sim-repo` with `C:/4DApp/recheck/preauthor-20261207/sim_230.py`.
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before; after `SLICE OK 4` |
| step 2 | RAN / SIMULATED | resync each `moved 0 changed 1 gone 0 claims re-keyed 2`; `GATES OK 19` |
| step 3 | SIMULATED | `:0` and `:0` |

### Exclusivity ###
Runs alone on `fix/T-AUD-230`, after T-AUD-229 (same files, other lines).

### Progress hook ###
T-AUD-230: 2500 RPM backpressure ≤1.5/>1.5 psi in both vocab copies; 4 claims re-keyed; SLICE OK 4, GATES OK 19.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

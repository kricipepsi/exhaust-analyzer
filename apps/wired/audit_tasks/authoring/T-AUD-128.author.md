# T-AUD-128 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-128; decisions 1-2 of `C:/4DApp/external_research/IDLE_RPM_SOLUTION.md`. Surveyed on
`fix/T-AUD-128` (f0ba1d48, = fix/T-AUD-193 tip): `C:/4DApp/recheck/scratch/survey_T-AUD-128.md`. Tier 3 (guard logic:
DNA fallback and the floor): Hydrogen high on the lane; second-model review.

### Verified context ###
1. Bucket names are `STABILIZED_IDLE`, `REGULATORY_HIGH_IDLE`, `STRESS_IDLE`, `COLD_OPEN_LOOP_INVALID`; no cold/fast-idle
   RPM state exists in OBDLab code (survey, grep `CURB_IDLE|COLD_IDLE|FAST_IDLE`: none). The decision's "remove cold/
   fast idle" is docs only (T-AUD-131).
2. All RPM bounds live in the YAML; `_rule_matches` resolves only `"stress_idle_rpm_target"`; no test calls
   `compute_bucket` directly (survey 1, 5, 6).
3. `ObdLabDnaView` has no idle fields; VINLab `VinDNA` has `idle_rpm_low` and `idle_rpm_high` (after T-AUD-193).
4. Rehearsal (scratch worktree of f0ba1d48, R1-R4 + the logset edit; `recheck/T-AUD-128/rehearsal.diff`): OBDLab
   `2 failed, 555 passed` before the logset edit (case 18 at 2400 rpm, the field list); after it only the field-list
   test fails. With `PYTHONPATH` (Windows `;`, proven to import the scratch tree): wired 193, ui 80; corpus
   `changed 0 of 314`, `family accuracy 223 of 314 (before 223)`, `gained 0 lost 0`. A POSIX-path `PYTHONPATH` did
   not take effect (imports came from `C:/4DApp/repo`).
5. **P1 before** `557 passed, 2 skipped` (survey 7). After = 557 + 7 = 564. **P2** wired 193 + 1 = 194.

### Rulings and the tradeoff that lost ###
- Per-vehicle bands are ±10 % around the DNA value, the tolerance STRESS_IDLE already uses. Lost: a maker min/max
  band (the data has one value per engine, not a band).
- The default bands sit in the YAML as `fallback` on the DNA condition. Lost: separate rules per case (two rules per
  state, order-dependent).
- The 2000 floor is a condition (`AT_LEAST`), so a low per-vehicle V11 cannot pull high idle under it. Lost: no floor
  (data minimum 2427 makes it unreachable today).
- Logset case 18 moves from 2400 to 2700 rpm (a synthetic case, source is the wiki definition). Lost: expecting
  STABILIZED_IDLE at 2400 (that would pin the T-AUD-194 defect).
- The no-match fallback to STABILIZED_IDLE is out of scope, registered as T-AUD-194.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | before 557 (fact 5); after the rehearsal 556 + field-list fail (fact 4); 564 by count |
| step 2 | SIMULATED | wired 193, ui 80 with the rehearsed code (fact 4); +1 by R5 |
| step 3 | DEFERRED | ruff clean on the edited files |
| step 4 | SIMULATED | P3 and `gained 0 lost 0` (fact 4) |

### Exclusivity ###
Runs alone on the lane, base `fix/T-AUD-128` (task commit on f0ba1d48); promote to `fix/T-AUD-128`.

### Progress hook ###
T-AUD-128: curb/high idle per vehicle ±10 %, defaults 650-900 / 2500-3000, floor 2000; obdlab 564, wired 194.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE).

### Correction history ###

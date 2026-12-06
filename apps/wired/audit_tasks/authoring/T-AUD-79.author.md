# T-AUD-79 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: fix plan G5c after ruling T-AUD-78; wiki part split to T-AUD-119 (strict split). Tier 3 (guard logic: verdict
prune gates). Survey and rehearsal by Cowork; `Plan: NONE` (every value set by ruling R1; the rehearsal is the plan).
Second-model review after the build.

### Verified context ###
1. Gate rows (`global_fault_registry.json`, 2026-12-06 on `fix/T-AUD-78`): ERR-CF-006 `longft1 GREATER_THAN_OR_EQUAL
   -10.0`; ERR-MW-003 `shrtft1 IN_RANGE [-10.0, 10.0]`; ERR-CT-003 (CAM_TIMING_RETARDED_MAP) `shrtft1 GREATER_THAN 5.0`.
2. The v1 registry repeats four fault_ids (ERR-CT-003, ERR-LC-004, ERR-MF-002, ERR-SF-001; Counter over the entry
   list). The second ERR-CT-003 (VVT_FAILURE) has no pid gate. A by-id dict keeps the last entry, so the test keys
   by (fault_id, gas_lab_state). Registered as T-AUD-120.
3. Rehearsal (`recheck/T-AUD-79/`): corpus 0 of 314 changed (223 equal); registry 557/5, comlab 621 → 629 with the
   new file, wired 193; new test 4 failed 4 passed on the base, 8 passed after; ruff check and format clean.

### Rulings and the tradeoff that lost ###
- **R1 values** (T-AUD-78). Lost: the code values (see the task file R1).
- **Split:** the two wiki band texts went to T-AUD-119 (inline tier 1, own pass line). Lost: one row with two pass
  lines.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | registry 557 passed 5 skipped; comlab 629 passed |
| step 2 | RAN | wired 193 passed; new test 8 passed (4 failed, 4 passed on the base) |
| step 3 | RAN | changed 0 of 314; accuracy 223 (before 223); gained 0 lost 0 |
| step 4 | RAN | patch saved from the rehearsal diff |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-79: G5c gates MW-003 [-25,10], CT-003 longft1 <= -10, CF-006 [-10,10] (ruling T-AUD-78).

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (Plan: NONE; rehearsed patch; no contradiction grep hit).

### Correction history ###
(none)

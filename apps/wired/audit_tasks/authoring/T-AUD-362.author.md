# T-AUD-362 — authoring sidecar (Windows Cowork, 2026-12-10, overnight)

Input: Codex findings in the T-AUD-354 and T-AUD-357 reviews (crosscheck `line` stale). Tier 2 on Opus 5.5 medium
headless (agy out, operator 2026-12-09).

### Verified context ###
1. P0/P1 measured 2026-12-10 on `audit-T-AUD-363` with the First action's command: comlab 230 drifted, obdlab 23,
   vinlab 65, dtclab 0, gaslab 0; file column drift 0 everywhere; comlab rows not in claims: CK0313-CK0319.
2. `retired.csv` holds CK0313, CK0314, CK0316, CK0317 (4 of the 7).
3. `resync_register.py:123-130` re-keys claims (`k["line"] = str(remap[...])`) and writes candidates and claims only.
4. `check_code_claims.py:28` `PREFIX = {"gaslab": "GK", "comlab": "CK", "rest": "RK", "vinlab": "VK"}`; `main()` ends
   with `CLAIMS OK group=...` at line 154.

### Rulings and the tradeoff that lost ###
- Sync once, keep it in resync, enforce it in the check. Lost: deleting the `line` column (people use it to find the
  rule); a sync script run by hand per row (the drift came back every row).
- One row, not three: the check without the resync update would fail every later phase 7 row; the resync update
  without the check would drift silently. Lost: strict split into three rows (each alone leaves the tree inconsistent).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the First action's command on `audit-T-AUD-363` printed the P0 counts (Verified context 1); after R1 the same command must print 0 |
| step 2 | DEFERRED | four `CLAIMS OK` on `audit-T-AUD-363` (T-AUD-363 review) |
| step 3, step 4 | DEFERRED | NEW tests; empty status |

### Exclusivity ###
Edits `crosscheck_comlab.csv`: one register row at a time.

### Progress hook ###
T-AUD-362: crosscheck line = claims line; resync keeps it; check enforces it.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

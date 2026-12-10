# T-AUD-398 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: handoff 20261210_1433 queue head; review T-AUD-396 finding 2 (router lift after the winner is fixed) and
review T-AUD-397 ruling (fault_family 91 -> 93; CF-001/MF-001 winners under a lifted sibling). Read-only survey,
tier 3, Opus 5.5 medium headless (agy out, operator 2026-12-09).

### Verified context ###
1. P1 and P2: printed 2026-12-10 from `apps/wired/v7/runs/20261210_143217/results.json` (run on the
   `audit-T-AUD-397` chain after T-AUD-399). T-AUD-402 (bad84739) changed only a gaslab wiki file and its audit
   candidates, so the branch `audit-T-AUD-398` gives the same run.
2. Lift code: `labs/comlab/comlab/core/fault_atlas_router.py:449-463` (read 2026-12-10): lift, re-sort, and
   `_reported_fault_score` on the named winner only; delta-v2 at `:467-488` re-renders through
   `_v2_render_ranked_rule`, off by default.
3. Probe pattern: `C:/4DApp/recheck/T-AUD-396/probe_router.py` exists.

### Rulings and the tradeoff that lost ###
- Survey before a build: the lift can move up to 12 verdicts and its place (shim vs router) changes which group and
  tiebreak see it. Lost: building option B straight from survey 396 (one case read).
- perception_flag rides here (T-AUD-399 deferred it): same rule set, one grep. Lost: its own row (too small).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | four lines `## Q1` ... `## Q4` |
| step 2 | DEFERRED | three `??` lines (the CREATE files) |

### Exclusivity ###
Read-only; writes only its three files, git-ignored run folders and `recheck/`. Can run beside any row that does not
change the corpus verdicts.

### Progress hook ###
T-AUD-398: router routing-tag lift order survey (12 cases with a sibling above the winner) + perception_flag.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

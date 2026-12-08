# T-AUD-203 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-203 (registered 2026-12-07 from the closing register CK0285 FIX_ESTIMATE; no row tracked it).
Tier 2 (bounded: one arm removed, one test): no survey, `Plan: NONE`. Code row: second review by Codex.

### Verified context ###
1. `labs/comlab/registry/integration_shim.py:961-965` on `fix/T-AUD-202`: `c2_decel_co = obs.obd_pids.get("decel_co_pct")
   or 0.0`; `is_cat_fail = (c2_index > 0.20) or (c2_decel_co > 0.8)`. The arm is the only engine reader of
   `decel_co_pct` (grep: no rule JSON names it; `_PID_DISPATCH` maps it).
2. P1 probe (Cowork, `_build_observation` on the T-COMA-28 test pattern): decel 1.5 / index 0.10 → CF-001 0.951,
   CF-002 0.801, CF-006 0.85, CF-007 0.70; decel 0.1 / index 0.10 → all None; index 0.30 → same scores either way.
3. No test, wiki or doc names decel CO (grep `labs/comlab/{tests,wiki,docs}`, `apps/wired/tests`, `docs`).
4. v7 corpus: 22 of 314 cases carry `decel_co_pct`; the 6 above 0.8 (CASE-015, CSV-121, CSV-122, EXT-232, EXT-233,
   PDF-HI-006) all have `catalyst_index_ratio` 0.70-0.83 > 0.20. Baseline on `fix/T-AUD-202`:
   `recheck/T-AUD-203/before.json`, `corpus_delta.py` → `changed 0 of 314`, family accuracy 223.

### Rulings and the tradeoff that lost ###
- **Remove the arm only.** Lost: also removing the `decel_co_pct` input (PID map, schema, wired, UI): a dead input
  is misleading, but it is a separate deliverable across four packages; registered as its own row.
- **Domain:** during deceleration fuel cut-off CO falls to about 0 %; a high decel CO points to fuel during decel
  (leaking injector, no cut-off), not to catalyst efficiency. Agrees with the closing basis.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | the P1 probe gives the case (a) scores the test rejects: 4 failures before R1 |
| step 2 | RAN | COMLab `921 passed, 5 skipped in 10.08s` on `fix/T-AUD-202` (Cowork, at authoring); wired 195 and UI 80 from HANDOFF_20261207_1736 |
| step 3 | SIMULATED | `grep -c decel_co` counts 3 lines before R1 (PID map, `.get`, comparison), 1 after |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-203: COMLab C2 gate — decel CO no longer marks the catalyst failed (CK0285).

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
- 2026-12-07 (before dispatch): COMLab after-count 925 → 929 (8 new cases, not 4).

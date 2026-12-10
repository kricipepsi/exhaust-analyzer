# T-AUD-404 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: review T-AUD-398 ruling 1 (option B). Code row, tier 3, Opus 5.5 medium headless, plan REQUIRED.

### Verified context ###
1. `fault_atlas_router.py` (read 2026-12-10 on `a087f16b`): prior block re-sort and confidence update `:412-423`;
   routing-tag lift `:439-465`; `if self._enable_delta_v2:` at `:470`; delta re-render `_v2_render_ranked_rule(` at
   `:489`; `_reported_score` `:106`, `_reported_fault_score` `:114`. `render_ranked_rule` is imported at `:320` from
   `registry.integration_shim` (`:1633`).
2. P2: survey T-AUD-398 Q3 B probe output (re-derived Q2 counterfactual by the reviewer: 8/1/6/0 on P2).
3. No test pins a verdict of a P2 case by id (grep `apps/wired/tests labs/comlab/tests labs/comlab/registry/tests`
   2026-12-10: only build-corpus and schema fixtures name CASE-012, CASE-018, CSV-068, CSV-100).

### Rulings and the tradeoff that lost ###
- B over A and C: review T-AUD-398 ruling 1.
- Rehearsal changed the design four times (each measured on the full corpus and three suites, see below):
  1. reported (capped) scores, any rule: EXP-N004 EF-001 -> MF-001 (family PASS->FAIL), ui MW-002 test fails. Lost.
  2. only rules the router lifted, reported scores: EXP-N004 -> LC-003 (family PASS->FAIL). Lost.
  3. raw scores, lifted by prior or tag: family 93 -> 84, but ui `test_e2e_mw002_fixture` MW-002 -> MF-001 (the
     "rough idle" symptom prior, no DTC). Lost: a prior is a symptom guess, the tag is DTC evidence.
  4. raw scores, routing-tag lift only, fault verdicts only: chosen (P2/P3/P4).
- No-fault verdicts never re-chosen: survey probe B turned NF-002 into LC-001 on CSV-068/YAML-CSV68.
- case_022 golden fixture (P0016 + CAM_TIMING_RETARDED_MAP chemistry): CT-009 cam_timing is the better answer than
  the 2026-06-21 snapshot MF-001; the fixture pins current behaviour by design ("Pin either the current verdict").
- Plan NONE: the rehearsal settles every choice the plan would have asked. Lost: a plan round trip.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1, step 2 | SIMULATED | design 4 applied by script (`C:/4DApp/recheck/T-AUD-404/sim_tag_only.diff`), restored by `git checkout`: comlab `1 failed, 1026 passed, 5 skipped` (only `test_comlab_regression[case_022_legacy_cam_signal]`, P4); wired `205 passed`; ui `138 passed` |
| step 3, step 4 | SIMULATED | same edit, run `20261210_153807` vs base `20261210_151939`: the 10 P2 cases, `compared 314`; fault_family 85, fault_code 150 (P3) |
| step 5, step 6 | DEFERRED | four `CLAIMS OK`; `OK facts` (base: T-AUD-401 state) |
| step 7 | DEFERRED | empty |

### Exclusivity ###
Edits `fault_atlas_router.py` and the comlab code register: no parallel row on comlab code or the corpus verdicts.

### Progress hook ###
T-AUD-404: router re-chooses the verdict after the routing-tag lift (survey 398 option B, tag only).

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; rehearsed; no contradiction grep hit).

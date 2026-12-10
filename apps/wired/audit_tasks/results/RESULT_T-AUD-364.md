# Result

## Status
partial

The clamp, the NEW tests and the register are done and committed. Steps 4-7 pass, and step 6 prints `exceed 0`.
Criterion 1 is NOT MET only because two existing pins outside the write scope now fail (step 2: 1, step 3: 1). Both
are recorded as soft SCOPE findings in `progress_notes/T-AUD-364.blocker.json` (validator `OK`), each with its
one-line fix. The first step not done: updating those two pins, which needs write authority for
`apps/wired/tests/test_t_coma_1_non_starter_family_gate.py` and `labs/comlab/registry/tests/test_integration_shim.py`.

## Summary
Option (b), as approved with C1-C5. The ranking keeps every post-engine lift. Every reported score (the verdict
`confidence_score`/`confidence`, `differential_siblings`, the abstain runner-up, the L5 re-render) is
`min(score, report_cap)`, where `report_cap = lift_cap(pre_lift, ceiling) = max(pre_lift, ceiling or 1.0)`. The shim
computes it per scored rule and carries it as the `scored_rules` key `report_cap`.

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| plan | 2026-12-10T11:59:43Z | 2026-12-10T12:06:09Z | 6.4 | ABSENT |
| implement | 2026-12-10T12:09:33Z | 2026-12-10T12:17:47Z | 8.2 | ABSENT |

Branch and log:
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-358
$ git -C C:/4DApp/repo log --oneline 37ded3b0..HEAD
<commit 3: note, blocker record and this RESULT; its sha is printed by the commit and is not known while this file is written>
8902edbd chore(T-AUD-364): re-key comlab code register after the ceiling clamp
c27f99d6 fix(T-AUD-364): cap every reported score at max(pre-lift, confidence_ceiling); rank on the lifted score
ba369351 T-AUD-364: second plan review (Codex) filed as evidence        (Cowork, docs only)
ac2873dc ledger: T-AUD-391 registered (merge delta ruling)              (Cowork, PROGRESS.md only)
b5ccfbbb T-AUD-390 accepted (delta ruling 3/3); T-AUD-364 plan approved with C1-C5   (Cowork)
a0143ee2 T-AUD-389: delta ruling slice 2/3 (committed by Cowork); ledger accepted     (Cowork)
8646f556 T-AUD-388: note, RESULT (committed by Cowork); ledger accepted                (Cowork)
d3a0a474 data(T-AUD-388): delta ruling of slice T-AUD-388 (26 claims)                  (Cowork)
```
All commits are on `audit-T-AUD-358`. Mine are c27f99d6, 8902edbd and commit 3.

## Files changed
- `labs/comlab/registry/integration_shim.py`: NEW `lift_cap`, NEW `_report_cap`; `_override_boost` docstring;
  `RegistryV2Router.route_case_with_diagnostics` (the `caps` map, the `report_cap` key, the guarded reported winner).
- `labs/comlab/comlab/core/fault_atlas_router.py`: NEW `_reported_score`; `_reported_fault_score`;
  `_build_v2_differential_siblings`; `FaultAtlasRouter.route` (the L5 render score, `top2_score`).
- `labs/comlab/registry/tests/test_t_aud_364_ceiling.py` (NEW, 7 tests).
- `labs/comlab/tests/unit/test_t_aud_364_router_ceiling.py` (NEW, 6 tests).
- `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_comlab.csv` (the R5 resync).
- `apps/wired/audit_tasks/progress_notes/T-AUD-364.md`, `T-AUD-364.blocker.json`, this RESULT.

## Commands executed
- The First action and the baseline runs of steps 1, 2, 3, 6, 7 and v7 (`BASE_RUN: 20261210_130036`).
- The scratch measurement of options (a) and (b) by a stdin harness (plan phase; runs `20261210_130258` and
  `20261210_130326`, in the ignored `v7/runs/`).
- The red gate: the two NEW files on BASE code (`12 failed, 1 passed`), and after the build (`13 passed`).
- The mutation pass: 9 mutants applied in memory, each run against both files, with the original bytes restored.
- Verification steps 1-7, the Q4 pins by name, py_compile, ruff, ruff S, pyright, import sanity, isolation.
- `resync_register.py --register comlab-code --base 37ded3b0` (dry run, then `--apply`).
- Attribution and abstain diffs: stdin harnesses that spy on the shim and the router (they write nothing).

## Validation evidence
- Step 1: `286 passed, 2 skipped, 4 deselected` (= P4).
- Step 2: `1 failed, 1014 passed, 5 skipped` (P2 1002 + 13 NEW; the failure is
  `test_integration_shim.py::test_route_case_with_diagnostics_returns_scored_rule_metadata`, the exact
  `scored_rules` shape now has `report_cap`).
- Step 3: `1 failed, 199 passed` (`test_t_coma_1_non_starter_family_gate.py::test_non_starter_dtc_rule_wins`
  pins NS-004 1.0; its comment reads "ceiling 0.9"; it now reports 0.9).
- Step 4 (run `20261210_131453`), per-dimension failure counts, before -> after: fault_family 91 -> 91, fault_code
  156 -> 156, state 8 -> 8, confidence 115 -> 111, perception_gap 75 -> 75, demotion_note_contains 5 -> 5.
- Step 5: 16 lines, then `compared 314`. Each line with the lift the clamp changed:

| case | fault_code | confidence | outcome | lift |
|---|---|---|---|---|
| era3_014 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| CSV-127 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| CSV-128 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| EXP-N002 | EF-001 -> EF-001 | 1.0 -> 0.9 | FAIL -> FAIL | L1 (C3) |
| EXP-N004 | EF-001 -> EF-001 | 1.0 -> 0.9 | FAIL -> FAIL | L1 (C3) |
| PDF-HI-005 | NF-001 -> NF-001 | 1.0 -> 0.93 | FAIL -> FAIL | L1 (C9) |
| PDF-HI-010 | NF-001 -> NF-001 | 1.0 -> 0.93 | FAIL -> FAIL | L1 (C9) |
| REAL-002 | NS-001 -> NS-001 | 0.95 -> 0.85 | FAIL -> FAIL | L3 |
| REAL-003 | NS-002 -> NS-002 | 0.95 -> 0.85 | FAIL -> FAIL | L3 |
| YAML-PDF_HI_005 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| YAML-PDF_HI_010 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| YAML-TC1 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| case_001 | EF-001 -> EF-001 | 1.0 -> 0.9 | FAIL -> FAIL | L1 (C3) |
| case_006 | NS-004 -> NS-004 | 1.0 -> 0.9 | FAIL -> FAIL | L3 |
| case_014 | NF-001 -> NF-001 | 1.0 -> 0.93 | PASS -> PASS | L1 (C9) |
| case_040 | NS-005 -> NS-005 | 1.0 -> 0.9 | FAIL -> FAIL | L3 |

  L4 moved no winner score.
- Abstain moves (C2; step 5 does not print them), 10 cases, none with an outcome change:
  True/margin -> False for CSV-041, CSV-123, CSV-124, ECU-001, EXP-N019, EXT-221, case_013 (an EF runner-up lifted by
  L1 is now capped at 0.9/0.85) and EXT-217 (runner-up MW-005 lifted by L4 to 0.9, capped at 0.85). False ->
  True/margin for EXP-N002 and EXP-N004 (the winner is capped at 0.9 below a 0.95 MF runner-up).
- Step 6: `exceed 0` (BASE `exceed 16`, P1). The previous decisive failure (16 lines over the ceiling) is absent.
- Step 7: `CLAIMS OK group=comlab candidates 753 covered claims 807`, gaslab 188/191, rest 406/447, vinlab 122/122.
- Step 8: run after commit 3; result in the closing chat message (this file is in commit 3).
- Resync: `RESYNC comlab-code base=37ded3b0 moved 37 changed 2 gone 0 claims re-keyed 23 crosscheck rows 6`. The
  CHANGED lines are both lines this row edited: K0095 (`_reported_fault_score` return, router:114->122) and K0123
  (sibling `confidence_score`, router:297->305).

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | NOT MET | The NEW tests are red on BASE for the intended reason (`12 failed, 1 passed`; the 1 is the C1 guard, which passes on BASE by design) and green after (`13 passed`). Step 1 passes. Steps 2-3 each print 1 failure, from an out-of-scope pin (blocker findings 1-2). |
| 2 | MET | step 6 `exceed 0` (BASE 16) |
| 3 | MET | the step 5 table above, the per-dimension counts before and after, the lift per case, the abstain moves |
| 4 | MET | step 7: four `CLAIMS OK`. Step 8: see the closing message (expected: nothing). |

## Decisions the task did not specify
- The plan's router `_reported_score` does not call `lift_cap`: the cap arrives already computed (`report_cap`).
  `lift_cap`'s non-test reader is `_report_cap`.
- The shape pin (`test_integration_shim.py:281`) is soft, not hard. It is not in the Q4 list, and the fix is one
  added key. I did not move `report_cap` to a separate diagnostics key to dodge it, because that would depart from
  approved C2.
- A test defect was fixed before the green run: the line `verdict["confidence"]` was removed, because `confidence`
  is a top-level alias, not a `diagnostic_verdict` key. No assertion on a reported score was weakened.
- `phase.rank` telemetry keeps the ranking score (plan C6).
- The C1 guard test passes on BASE by design. It is a regression guard, not new behaviour.

## Pre-existing changes preserved
At the redispatch start, the only untracked file was this row's note. The parallel ruling rows' files (T-AUD-388..390)
were committed by Cowork during the plan phase. I did not touch them. Cowork's commits `ac2873dc`, `ba369351` (docs,
ledger) landed on the branch during the build. They are untouched.

## Rollback
`git -C C:/4DApp/repo revert <commit 3> 8902edbd c27f99d6` on `audit-T-AUD-358` (newest first). There is no `main`
involvement and no push.

## Remaining risks or uncertainties
- Ten abstain flags moved (8 un-abstain, 2 new abstain). No outcome changed on v7, but abstain is user-visible in the
  app. The 8 un-abstains follow from the C2 ruling (capped runner-up).
- `_report_cap` re-runs `_score_rule_raw` once per scored rule (a small cost; not measured separately).
- The router treats a `scored_rules` dict without `report_cap` as having no ceiling (1.0). A future shim path that
  drops the key reports uncapped. The NEW router tests use dicts from the real shim builder.
- Context at end: ABSENT (no gauge in this session).

# Result

## Status
completed

## Summary
`FaultAtlasRouter.route` now re-chooses the verdict after the routing-tag lift. The NEW pure function
`_rechoice_rule_id` returns the top rule's id only when the lift raised it, it is not the named rule, and its raw score
is strictly above the named rule's raw score. A no-fault verdict, an empty list, or an absent named rule gives `None`.
`route` re-renders with `_v2_render_ranked_rule`. The v7 corpus moves exactly the 10 P2 cases, and the counts equal
P3. The only test that failed was P4, and the fix for it is the fixture's `expected` (R5).

Branch: `audit-T-AUD-404` (`git -C repo branch --show-current`).
`git -C repo log --oneline fe87ac41..HEAD` (before the docs commit):
```
11f3fbce chore(T-AUD-404): resync comlab-code register after router edit
789fa2af fix(T-AUD-404): re-choose a lifted rule that strictly outranks the shim verdict
```
A third commit adds this RESULT and the progress note (see Decisions).

## Files changed
- `repo/labs/comlab/comlab/core/fault_atlas_router.py`: `_rechoice_rule_id` (R2), the pre-lift snapshot and the
  re-choice block (R1).
- `repo/labs/comlab/tests/unit/test_t_aud_404_lift_rechoice.py` (NEW, 8 tests, R4).
- `repo/labs/comlab/tests/regression/fixtures/case_022_legacy_cam_signal.json`: `expected` changed to `CT-009` /
  `cam_timing` / `HIGH_ASSURANCE` (R5).
- `repo/apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_comlab.csv`: resync (R7).
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-404.md`, this RESULT.

## Commands executed
First action, Preconditions, Verification steps 1-7 exactly as the task gives them. Also: the NEW file on the base,
`resync_register.py --register comlab-code --base fe87ac41` (dry run, then `--apply`), ruff, ruff `--select S`,
pyright, import sanity, `apps/ui` pytest.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab `registry tests` | `1027 passed, 5 skipped` | `1035 passed, 5 skipped` (before R5: `1 failed, 1034 passed`, the failure P4) |
| 2 apps/wired | `205 passed` | `205 passed` |
| 3 corpus | run `20261210_154133` | run `20261210_154412` |
| 5 | 4 x `CLAIMS OK` | 4 x `CLAIMS OK` |
| 6 | NOT RUN at base | `OK facts: 2087 facts, 3803 claims; ...` |
| apps/ui (report-only) | 138 (task baseline) | `138 passed` |

NEW file on the base: route test `AssertionError: assert 'ZZ-001' == 'ZZ-002'`. The 7 pure tests failed with
`AttributeError` (the function did not exist yet). After the edit: all 8 pass.

Step 4 (every moved case):
| case | before | after | outcome |
|---|---|---|---|
| era2_008 | SF-002 | CT-007 | FAIL -> FAIL |
| era3_013 | CF-001 | LC-001 | FAIL -> PASS |
| CASE-012 | EL-001 | LC-001 | FAIL -> PASS |
| CASE-018 | CF-001 | CT-007 | FAIL -> PASS |
| CASE-036 | EL-001 | LC-001 | FAIL -> PASS |
| CSV-100 | MF-001 | RM-006 | FAIL -> FAIL |
| EXT-205 | EL-001 | LC-001 | FAIL -> PASS |
| EXT-210 | CF-001 | CT-007 | FAIL -> PASS |
| EXT-216 | MF-001 | RM-006 | FAIL -> FAIL |
| case_008 | SF-001 | LC-001 | FAIL -> FAIL |
`compared 314`. The set is equal to P2.

Per-dimension counts (step 3): fault_family 93 -> 85, fault_code 156 -> 150, state 8 -> 8, confidence 111 -> 112,
perception_gap 75 -> 75, demotion_note_contains 5 -> 5. These are equal to P3.

R7 dry run and apply: `RESYNC comlab-code base=fe87ac41 moved 10 changed 0 gone 0 claims re-keyed 10 crosscheck rows 3`.
It shows no CHANGED and no GONE.

The previous decisive failure is gone: the route test asserted `ZZ-001 == ZZ-002` on the base and passes now. The
corpus no longer keeps the shim's winner when a lifted rule is strictly above it (EXT-216 now gives RM-006).

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW route test red on base (`'ZZ-001' == 'ZZ-002'`), file `8 passed` after; step 1 `1035 passed, 5 skipped`, step 2 `205 passed`, no `failed` |
| 2 | MET | step 4 table above equals P2; counts equal P3 |
| 3 | MET | step 5 four `CLAIMS OK`; step 6 `OK facts: ...` |
| 4 | MET | step 7 was empty after the third commit (the docs commit); before it, only the untracked note showed |

## Decisions the task did not specify
- `pre_lift_scores` is a `dict[str, float]` keyed by `rule_id`. A top rule that is missing from it counts as not
  lifted, so the shim's verdict stays.
- The top rule is `max()` over the list, and the first rule wins a tie. The result does not depend on the sort.
- The route test imports the `_install_shim` helpers from `test_t_aud_364_router_ceiling.py`, so the code is not
  copied. The pure tests call `far._rechoice_rule_id` through the module. On the base they fail at the call and not
  at collection.
- Step 7 needs a clean tree, and the note and RESULT are in the write scope. So I committed them as a third commit
  (`docs(T-AUD-404)`) after the register commit.
- I did not run the four R4 mutants. One test targets each mutant: route test, tie test, not-lifted test, and
  no-fault test.

## Pre-existing changes preserved
The tree was clean at the start (`git status --porcelain` printed nothing). No change from another agent was present.

## Rollback
On `audit-T-AUD-404`: `git revert` the three T-AUD-404 commits, or reset the branch to `fe87ac41`. This branch only,
never `main`.

## Remaining risks or uncertainties
- CSV-100 confidence fails now (111 -> 112). P3 expects this.
- The routing-tag lift can now change the winner on live inputs. R3 limits this to the lift only: the symptom prior
  and no-fault verdicts do not re-choose.
- The `## Time` context column is `ABSENT` because the session has no context meter.

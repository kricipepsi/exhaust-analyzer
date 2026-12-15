# Result

## Status
completed

## Summary
Margin abstention in `FaultAtlasRouter.route()` now compares the winner with the highest reported (capped) score of any other-family rule (R1), not with the first rival by ranking score. `_build_v2_differential_siblings()` now lists siblings in descending reported score (R2). Probe D7 changed from REPRO to `NOREPRO D7`. Two NEW unit tests (R3) fail on BASE and pass now.

## Files changed
- `repo/labs/comlab/comlab/core/fault_atlas_router.py` (margin loop and sibling sort only; +5 −4)
- `repo/labs/comlab/tests/unit/test_t_aud_671_d7_reported_margin.py` (NEW, 2 tests)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-820.md` (NEW)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-820.md` (NEW)

## Commands executed
- First action and Preconditions (task text), on BASE `a112cbca`.
- Verification steps 1-4 on BASE and after commit 1 (steps 2-3 with `timeout 280`, see Decisions).
- Red gate: `cd labs/comlab && PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -p no:cacheprovider -q tests/unit/test_t_aud_671_d7_reported_margin.py`.
- `$PY -m py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on both `.py` files; deployed-layout import sanity.
- Mutants: `C:/4DApp/recheck/t820_mut.py` (applies each mutant, runs the NEW tests, restores the file).

## Validation evidence
| step | BASE | after |
|---|---|---|
| 1 probe D7 | `REPRO D7 abstained=False sibs=[('MF-001', 0.8), ('EL-001', 0.885)] ...` | `NOREPRO D7 abstained=True sibs=[('EL-001', 0.885), ('MF-001', 0.8)]` |
| 2 comlab | `1150 passed, 5 skipped` | `1152 passed, 5 skipped` (no failed, no error) |
| 3 wired | `282 passed` | `282 passed` |
| 4 status | empty | no line for this row's files after commit 2; parallel-row lines listed below |

Red gate on BASE: (a) `assert False is True` on `verdict.abstained`; (b) `assert ['MF-001', 'EL-001'] == ['EL-001', 'MF-001']`.
Mutants: sibling sort on raw `score` → (b) fails; margin rival = first by ranking score → (a) fails.
ruff: All checks passed. pyright: 0 errors. Import sanity: `import ok`.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the stated after-state (table above). |
| 2 | MET | Both NEW tests fail on BASE for the ruled reason (red-gate lines above, also in the note). |
| 3 | MET | `git diff a112cbca HEAD --stat`: only the four paths in `### Files to touch ###` after commit 2. `git diff a112cbca --stat` (with working tree) also shows the uncommitted files of parallel rows; they are not mine. |

## Decisions the task did not specify
- Verification steps 2-3 ran with `timeout 280`, not `600`: AGENTS.md caps a command at 5 minutes. Each suite finishes in about 1 minute.
- Sibling order uses `sorted(..., key=_reported_score, reverse=True)` (stable: ties keep ranking order), and the list is not sorted in place.
- R3 "raw score" mutant for the margin read as the rival chosen by ranking score. The literal mutant (raw `score` value in the margin check) is already killed by `test_t_aud_364_router_ceiling.py::test_siblings_and_abstain_use_capped_runner_up`, so I did not duplicate it.
- The NEW test reuses `_install_shim`, `_rule`, `_sanitized` from `test_t_aud_364_router_ceiling.py`, as the D3/D4 tests do.

## Pre-existing changes preserved
Parallel rows changed files on this branch's working tree during the session. I did not touch or stage them: `apps/ui/app.py`, `apps/ui/ui_payload.py`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/tests/unit/test_rank_candidates.py`, `labs/gaslab/tests/unit/test_rule_engine_reachability.py`, `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md`, `labs/gaslab/wiki/10_limited_scope_confidence.md`, `apps/ui/tests/test_t_aud_780_d5_symptom_without_dna.py`, `labs/gaslab/tests/unit/test_t_aud_673_d1_vvt_dtc_gated.py`, and the progress notes and results of T-AUD-803, 814 and 818.

## Rollback
`git -C C:/4DApp/repo revert <commit 2> 84e35814` on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- `ruff --select S` reports 6 × S101 (`assert`) in the NEW test. This is the repo's test convention (the D4 test has 9). The router file has none.
- Rows T-AUD-822/823/824 edit the same file next; this commit changes only the margin loop and the sibling builder.

## Branch and log
```
audit-T-AUD-fixes-20261211
ded13965 docs(T-AUD-820): progress note and result
84e35814 fix(T-AUD-820): margin abstention and sibling order use the reported score (T-AUD-671 D7)
```
`git diff a112cbca HEAD --stat`: 4 files changed (the four paths in `### Files to touch ###`). A third commit adds only this log block and the finish row of `## Time`.

# Result

## Status
completed

## Summary
`perception_contradiction.detect` now evaluates the VPWR rail band before the `normalized_obd_lambda is None` return
and the Lambda Truth return. `RAIL_OUT_OF_BAND` is therefore present on every path when the gate is on and the rail is
out of band. The bias-suppressing early return stays in its original place, so the non-qualifier fields of every path
are unchanged. Probe D8 moved from `REPRO` to `NOREPRO`. The new test (4 cases) fails on BASE and passes after the fix.

## Files changed
- `labs/comlab/comlab/core/perception_contradiction.py`: `detect()` order only (18+/13−), commit `8c1c123a`
- `labs/comlab/tests/unit/test_t_aud_671_d8_vpwr_rail.py`: NEW, 4 tests, commit `8c1c123a`
- `apps/wired/audit_tasks/progress_notes/T-AUD-821.md`, `T-AUD-821.blocker.json` (soft-only, `stopped: false`), and this file: commit 2

## Commands executed
- First action: `git status --porcelain && git branch --show-current && git rev-parse --short HEAD` → branch `audit-T-AUD-fixes-20261211`, BASE `aecc216a`
- Preconditions loop → `checked`, no `MISSING`
- Verification 1–3 on BASE and after (see below)
- Red run: `pytest -q --tb=line tests/unit/test_t_aud_671_d8_vpwr_rail.py` on BASE code → `2 failed, 2 passed`
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe <2 files>`
- Deployed-layout import: `$PY -c "import sys; sys.path[:0]=['.','apps/ui']; from wired import diagnose"`
- Blocker validator: `validate_blocker_record.py ... T-AUD-821.blocker.json` → `OK`

## Validation evidence
- Step 1 base: `REPRO D8 qualifiers_none=(), qualifiers_abn=() vs 'RAIL_OUT_OF_BAND' present in both when VPWR=10.5V`
- Step 1 after: `NOREPRO D8 qualifiers_none=('RAIL_OUT_OF_BAND',), qualifiers_abn=('RAIL_OUT_OF_BAND',)`
- Step 2 base: `1152 passed, 5 skipped` (spec said 1150; soft finding 1)
- Step 2 after: `1159 passed, 5 skipped`, no `failed` and no `error`. This row adds 4 tests (`4 tests collected`). The remaining +3 are parallel work in the tree (T-AUD-820 `36e9dbed`, T-AUD-814's untracked `registry/tests/test_t_aud_775_d2_ef004_gating.py`).
- Previous decisive failure absent: `assert 'RAIL_OUT_OF_BAND' in ()` (red-run lines 23 and 39) no longer occurs, and the probe no longer prints `REPRO`.
- One earlier full run, made while T-AUD-814 was editing `registry/rules/ecu_fault.json` in the tree, printed `3 failed, 1155 passed`. Two later runs printed `1159 passed`, and `-rf` listed no failures. Not reproduced.
- Lint/type: ruff `All checks passed!` (both, plus `--select S`); pyright `0 errors, 0 warnings, 0 informations`; import `ok`.
- Step 3 after commit 1: this row's only lines were its note and blocker (committed in commit 2). Parallel-row lines left alone:
  `M apps/wired/tests/test_t_coma_1_non_starter_family_gate.py`, `M apps/wired/tests/test_t_coma_6_firing_predicate.py`,
  `M labs/comlab/registry/rules/ecu_fault.json`, `M labs/comlab/registry/tests/test_ecu_fault_rules.py`,
  `M labs/comlab/registry/tests/test_no_fault_rules.py`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-814.md`,
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-825.blocker.json`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-825.md`,
  `?? labs/comlab/registry/tests/test_t_aud_775_d2_ef004_gating.py`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 `NOREPRO D8`; Step 2 `1159 passed, 5 skipped`, no failed/error; Step 3 no lines for this row's files after commit 2 |
| 2 | MET | On BASE: (a) `:23 assert 'RAIL_OUT_OF_BAND' in ()`, (b) `:39 assert 'RAIL_OUT_OF_BAND' in ()`; (c) passes on BASE as designed (absence case) |
| 3 | MET (interpreted) | `git diff aecc216a --stat -- <scope>` and `git show --stat 8c1c123a` list only the two code/test paths; commit 2 adds only the note, blocker and result. A literal `git diff aecc216a --stat` also lists other rows' commits that landed on the shared branch (`7b85c2b8`, `269bf6b1`, `36e9dbed`, `28847ce3`, `829d50f2`); soft finding 2 |

## Decisions the task did not specify
1. Shape of the move: I hoisted the condition and the qualifier append, not the whole block. The old block needs `delta` (not
   defined before the None return), and it returns `guard_suppressed=False`, which would have changed the Truth-path guard.
2. Tests pass `enable_vpwr_gate=True` (the gate is off by default; probe D8 does the same).
3. Test (c) covers both early-return paths with 13.8 V.
4. Base count 1152 taken as measured (spec said 1150).

## Pre-existing changes preserved
Files of T-AUD-814, T-AUD-803 and T-AUD-825 and the coma tests were present or appeared during the session. None was
staged or edited. Commits by others on the branch during the session: `7b85c2b8`, `269bf6b1`, `36e9dbed`, `28847ce3`, `829d50f2`.

## Rollback
`git -C C:/4DApp/repo revert <commit-2> 8c1c123a` on the task branch (never `main`).

## Remaining risks or uncertainties
- The transient `3 failed` full-suite run is unattributed (it ran during a parallel row's in-tree edits). Cowork may want
  to rerun the comlab suite after T-AUD-814 settles.
- Downstream: with the gate on, a no-λ or Truth-path result now carries `RAIL_OUT_OF_BAND`, and `integration_shim.py:1454`
  reads it. That is the intended D8 behaviour. The default gate is off, so default runs are unchanged.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline aecc216a..HEAD     # before commit 2
829d50f2 audit: T-AUD-803 accepted (score 5, Codex APPROVE; soft >=3 re-pin upheld); T-AUD-825 correction 01 (B65)
28847ce3 ledger: T-AUD-820 (score 4; Cowork mutant-guard test after Codex) and T-AUD-818 (score 5; Codex R3(c) finding ruled out of scope: DNA-ticked triage unchanged by design) accepted
8c1c123a fix(T-AUD-821): VPWR rail qualifier set before detect() early returns (T-AUD-671 D8)
36e9dbed test(T-AUD-820): mutant guard for the raw-score margin (Codex second review)
269bf6b1 docs(T-AUD-803): progress note, blocker record and result
7b85c2b8 audit: T-AUD-814 correction 01 (B64: re-pin four D2-artefact tests)
```
This row's commits: `8c1c123a` (code and test) and the `docs(T-AUD-821)` commit that adds this file. The others are
Cowork or parallel-row commits on the shared branch. All of them are on `audit-T-AUD-fixes-20261211`; none is on `main`.

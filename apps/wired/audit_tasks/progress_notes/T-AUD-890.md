# T-AUD-890 progress note

Row: T-AUD-890 (defect T-AUD-673 D17, `audit/logic_20261213/triage/S5.md:25`). Plan: NONE.

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`):

```
?? apps/ui/tests/test_t_aud_780_d4.py
?? apps/wired/audit_tasks/progress_notes/T-AUD-871.md
audit-T-AUD-fixes-20261211
28666d97
```

BASE = `28666d97`. The two untracked files belong to parallel rows (T-AUD-871, and a UI test of another batch row). I
leave them alone.

Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D17 adjusted_lambda=[0.9, 0.805] (min > max) for target_lambda_v112=0.80 vs non-inverted interval min <= max`
2. `419 passed, 1 skipped, 4 deselected in 74.25s (0:01:14)`
3. Only the two parallel-row lines above.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `28666d97`, only parallel-row files in
  `git status`; the probe prints REPRO; the suite prints the authored count `419 passed, 1 skipped, 4 deselected`.
- (b) The probe fails for the R1 reason: `lo = max(0.795, 0.90) = 0.90` and `hi = min(0.805, 1.15) = 0.805`, clamped
  separately at `rule_engine.py:190-191`. The NEW test's decisive cases will fail on BASE for the same reason (recorded
  below after the red run).
- (c) Independent expected values: the generic NORMAL_OPERATION λ window in the ontology is `{min 0.97, max 1.03}`
  (printed with `load_ontology()`). v112=0.80 gives the clamped window `[0.90, 0.805]` (inverted) → expect `[0.97, 1.03]`.
  v112=2.0 gives `[1.995, 1.15]` (inverted) → expect `[0.97, 1.03]`. v112=1.00 gives `[0.995, 1.005]` (not inverted) →
  unchanged override. This agrees with the probe and the triage row.
- (d) No contradiction prevents implementation. The existing test
  `tests/unit/test_rule_engine.py::test_coc_lambda_clamped_to_sane_floor_ceiling` pins the D17 defect itself
  (`min == 0.90`, `max == 0.805`). R3 allows a re-pin in a separate commit; it is a soft SCOPE finding.
- (e) Teach-back: in `_coc_adjust_normal_bounds`, when the separately clamped per-vehicle window has `lo > hi`, the
  function keeps the generic λ window and does not apply the override. The decisive check is the probe printing
  `NOREPRO D17` and the NEW test showing v112=0.80 and 2.0 give the generic window, while v112=1.00 still gives
  `[0.995, 1.005]`.

## Assumptions worked past

- The triage row cites `rule_engine.py:157-158`; the code is at `:190-191` (inside the task's `:184-191`). The task is
  right; the triage line numbers are stale. No stop.
- The NEW test goes at `labs/gaslab/tests/test_t_aud_673_d17.py` as `### Files to touch ###` names it, not under
  `tests/unit/` where the sibling `test_t_aud_673_d*.py` files are. `testpaths = ["tests"]` collects it.
- Equal bounds (`lo == hi`, e.g. v112=0.895) are not inverted; the override still applies. R1 says only `lo > hi`.

## Red run (criterion 2)

`cd labs/gaslab && pytest -q tests/test_t_aud_673_d17.py` on BASE code: `2 failed, 1 passed`. Failure lines:
`E       assert 0.9 <= 0.805` (v112=0.80) and `E       assert 1.995 <= 1.15` (v112=2.0). The guard case (1.00) passes
on BASE, as the task allows.

## Implementation

`labs/gaslab/gaslab/rule_engine.py:192`: the override `adjusted["lambda"] = {"min": lo, "max": hi}` now runs only when
`lo <= hi`. Otherwise `adjusted["lambda"]` stays the generic signature window (from `dict(signature)`). Both constants and
the schema range are unchanged; no new number. Rejected approach: swap or collapse `lo`/`hi` to one clamp edge, because R1
rules "keep the generic window". Commit `ce1f73f6`.

Mutant (R2): `git checkout 28666d97 -- labs/gaslab/gaslab/rule_engine.py`, run the NEW test → `2 failed, 1 passed`;
then `git checkout HEAD -- labs/gaslab/gaslab/rule_engine.py` (diff empty after).

## Blocked

One soft SCOPE finding (record: `T-AUD-890.blocker.json`, validator `OK`).
- After the fix, the suite gives `1 failed, 421 passed, 1 skipped, 4 deselected`. The one failure is
  `tests/unit/test_rule_engine.py::test_coc_lambda_clamped_to_sane_floor_ceiling`, which pins the D17 defect itself
  (`min == 0.90`, `max == approx(0.805)`; `min == approx(1.195)`, `max == 1.15`). R3 allows its re-pin.
- `impl_guard` denied the write: `"...\tests\unit\test_rule_engine.py" ... is denied: it is not in ### Files to touch ###
  of T-AUD-890`. Cause: the task line 77 entry `repo/labs/gaslab/tests` has no trailing `/`, and `impl_guard.py:98`
  treats only a token that ends in `/` or `\` as a directory. I did not work around the guard.
- Re-pin owed (separate commit, message naming the test): in that test, replace the four assertions with
  `assert adjusted_low["lambda"] == sig["lambda"]` (v112=0.80, clamped `[0.90, 0.805]` inverts) and
  `assert adjusted_high["lambda"] == sig["lambda"]` (v112=1.20, clamped `[1.195, 1.15]` inverts), and update the two
  comments to say the generic window is kept (T-AUD-673 D17).

## VERIFICATION GATE

Run from `C:/4DApp/repo` at HEAD after `ce1f73f6`.
1. Probe: `NOREPRO D17` (base: `REPRO D17 adjusted_lambda=[0.9, 0.805] ...`). Expected after-state: MET.
2. Suite: `1 failed, 421 passed, 1 skipped, 4 deselected` (base `419 passed, 1 skipped, 4 deselected`; +3 NEW tests
   pass). The one failure is the R3 pin above. Expected after-state (no `failed`): NOT MET until the re-pin lands.
3. `git status --porcelain`: after commit 2, only parallel-row files (T-AUD-884 note and blocker).
- py_compile/ruff/ruff -S: `All checks passed!` on `rule_engine.py` and `test_t_aud_673_d17.py`.
- pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.
- Import sanity (`from wired import diagnose`, deployed layout): `import ok`.
- `audit/tools/isolation.py`: `violations: 0`.
- `audit/tools/baseline.sh`: NOT RUN (the task's Verification does not name it; the gaslab suite covers the touched file).
Verdict: BLOCKED on one in-scope gate (step 2), for the soft SCOPE finding only.

## CODE REVIEW

- Scope: the diff is one condition and one re-indented line in `_coc_adjust_normal_bounds`, plus the NEW test file. No
  drive-by edit. The docstring line "clamped to a sane floor/ceiling" stays true.
- Contracts: no new field, key or function (anti-orphan: nothing new).
- Provenance: no new numeric literal in production code. The inline comment cites T-AUD-673 D17.
- Boundaries: no cross-lab import. Tests: no network; NEW test uses the ontology NORMAL_OPERATION signature, as the probe
  does.
- Boundary cases: v112 None or confidence not HIGH → unchanged path; `lo == hi` (e.g. v112=0.895) → not inverted, the
  override applies (R1 names only `lo > hi`).
No finding.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-15T22:57:57Z | 2026-12-15T23:03:14Z | 5 | ABSENT |

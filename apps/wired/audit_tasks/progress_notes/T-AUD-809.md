# T-AUD-809 progress note

Task: `apps/wired/audit_tasks/T-AUD-809_logic_fix_dead_cat_dual_idle_809(2).md` (plan: NONE).

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`),
2026-12-14T23:22:12Z:
- branch `audit-T-AUD-fixes-20261211`; `BASE = f0e691c2`.
- `git status` lines: only untracked files of parallel rows T-AUD-819 and T-AUD-823 (their notes and RESULT).
- T-AUD-810 is accepted (`fb43c37c ledger: T-AUD-810 accepted`), so the start condition holds.

Preconditions: `checked`, no `MISSING` line.

Verification on the base (HEAD `f0e691c2`):
```
1. REPRO D7 dead_cat_chem=UNCLASSIFIED cat_not_lit_co2_min=13.5 diagnose=CF-001(0.901) vs CATALYST_OVERWHELMED (CF-001 1.000)
2. 351 passed, 1 skipped, 4 deselected in 24.61s
3. 284 passed in 42.58s
4.  M labs/comlab/registry/integration_shim.py
    M labs/comlab/registry/schema_v2.py
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-815.md
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-819.blocker.json
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-819.md
   ?? apps/wired/audit_tasks/results/RESULT_T-AUD-819.md
   ?? labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py
```
Step 1 matches. Step 2 is 351, not 345; step 3 is 284, not 282 (soft, findings 1 and 2 in `T-AUD-809.blocker.json`).
Step 4 lines are all files of parallel rows (T-AUD-815, T-AUD-819, T-AUD-776 work); this row leaves them alone.

## Readiness challenge

- (a) Starting state: branch and probe text match; the Rule 7.6 block is at `labs/gaslab/gaslab/resolution.py:500-566`;
  the survivor loop ends with `survivors = new_survivors` at line 566. Counts differ from the task (soft, findings 1-2).
- (b) The red test is R2(a). On BASE, the probe reading (HC 150, CO 0.7, CO2 12.8, O2 0.8) has λ 1.012 at both speeds,
  so the in-window branch runs and `has_dead_both` is true, but no catalyst candidate reaches the loop (no box with CO2
  >= 13.5 matches), so `classify` returns `UNCLASSIFIED`. R2(a) fails on `assert chem == CATALYST_OVERWHELMED`.
- (c) Independent value: the R1 append, applied in memory to the source (`C:/4DApp/recheck/T-AUD-809/dry_run.py`),
  makes the probe print `NOREPRO D7`. This equals the expected after-state of Verification step 1.
- (d) No contradiction prevents implementation. R2(b) is a guard: BASE already gives `UNCLASSIFIED` for the dead-at-idle
  only reading, so it passes on BASE (soft, finding 3). Its mutant is "append whenever `idle_is_dead`".
- (e) Teach-back: after the Rule 7.6 survivor loop, a reading dead at both speeds gets `CATALYST_OVERWHELMED` when no
  catalyst state survived. The decisive check is the D7 probe changing from REPRO to NOREPRO, with R2(a) red on BASE
  and green after, and red again when the R1 append is removed.

## Assumptions worked past

1. Base counts are the measured 351 (gaslab) and 284 (apps/wired). Later rows (T-AUD-810, T-AUD-823) added tests after
   the task was written. The after count for gaslab is 351 + 2 = 353; apps/wired stays 284.
2. Criterion 2 applies to R2(a) only. R2(b) asserts behaviour BASE already has; it gets its own mutant instead.
3. Signatures: no new function. `apply_differentiators(...) -> list[str]` is unchanged; only its Rule 7.6 block grows
   by one conditional append. Approach rejected: changing the dead bands or the OVERWHELMED box (R1 forbids new numbers).

## Red gate

`cd labs/gaslab && pytest -q tests/unit/test_t_aud_673_d7_dead_cat_dual_idle.py` on BASE (test file only, code unchanged):
```
E       AssertionError: assert <ChemicalSign...UNCLASSIFIED'> == <ChemicalSign..._OVERWHELMED'>
E         - CATALYST_OVERWHELMED
E         + UNCLASSIFIED
1 failed, 1 passed in 0.81s
```
R2(a) fails for the reason R1 names (dead at both speeds falls through to `UNCLASSIFIED`). R2(b) passes (guard).

Mutants (in memory, `C:/4DApp/recheck/T-AUD-809/mutants.py`):
```
M1 drop R1 append: test_d7_dead_at_both_speeds_resolves_overwhelmed FAIL
M1 drop R1 append: test_d7_dead_at_idle_only_is_not_overwhelmed PASS
M2 append on idle_is_dead alone: test_d7_dead_at_both_speeds_resolves_overwhelmed PASS
M2 append on idle_is_dead alone: test_d7_dead_at_idle_only_is_not_overwhelmed FAIL
```

## VERIFICATION GATE

Verdict: CLEAN. Run after commit `809b2260`.
```
1. NOREPRO D7                                         (base: REPRO D7 dead_cat_chem=UNCLASSIFIED ...)
2. 353 passed, 1 skipped, 4 deselected in 32.07s      (base 351 + 2 NEW; no failed, no error)
3. 284 passed in 53.32s                               (base 284, unchanged)
4. git status --porcelain: no line for this row's code or test files. Lines left alone:
    M  apps/wired/audit_tasks/PROGRESS.md            (staged by another party, not this row)
   ?? apps/wired/audit_tasks/progress_notes/T-AUD-815.blocker.json, T-AUD-815.md (parallel row)
   (this row's note, blocker record and RESULT go in commit 2)
```
Task-end gates on the two touched `.py` files:
- `py_compile`: compiled. `py -m ruff check`: All checks passed.
- `py -m ruff check --select S`: `resolution.py` All checks passed; the test file has 2 × S101 (pytest `assert`).
  The sibling `test_t_aud_673_d8_overwhelmed_variable_lambda.py` gives 7 × S101 on the same check: the repo pattern.
- pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.
- Import sanity (deployed layout): `import ok`.
- Isolation: `violations: 0`.
- Anti-orphan: no new name, field or function.
- Criterion 3: `git diff f0e691c2 --stat -- labs/gaslab` lists only `resolution.py` and the NEW test. The unscoped
  `git diff f0e691c2 --stat` also lists comlab files of commit `303969a4` (T-AUD-815, a parallel row) made after BASE.

## CODE REVIEW

Verdict: CLEAN.
- Scope: 5 added lines, inside the Rule 7.6 in-window branch, after the survivor loop. The out-of-window branch
  (T-AUD-810), Rule 8.9 and the probe are untouched.
- Contracts: no payload field added. Provenance: no new number; the dead bands are reused through `has_dead_both`.
- Boundaries: no cross-lab import. Tests: no network; they call `classify` as the probe does.
- Duplication: the append runs only when neither catalyst state is in `new_survivors`, so it adds no duplicate.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, readiness, implement, verify, commit 1 | 2026-12-14T23:22:12Z | 2026-12-14T23:27:14Z | 5 | ABSENT |
| note, RESULT, commit 2 | 2026-12-14T23:27:14Z | 2026-12-14T23:28:10Z | 0 | ABSENT |

No clock was read between the First action and commit 1, so that span is one phase. Stop rule 60 min: not reached.

Total: 2026-12-14T23:22:12Z to 2026-12-14T23:28:10Z.

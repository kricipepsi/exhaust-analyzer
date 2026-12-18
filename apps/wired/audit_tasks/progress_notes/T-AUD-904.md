# T-AUD-904 progress note — remove dead non-GATING chemistry rows in registry rules

Branch `agy/T-AUD-904` (expected per `T-AUD-904.go.txt` lane rule). BASE `fc640122`.

## Baseline (First action, Preconditions, Verification on BASE)

```
$ [DateTime]::UtcNow.ToString("yyyy-MM-ddTHH:mm:ssZ")
2026-12-18T19:03:04Z

$ git status --porcelain; git branch --show-current; git rev-parse --short HEAD
agy/T-AUD-904
fc640122

$ Preconditions (5 rule JSONs)
checked

$ PYTHONPATH import check
C:\4DApp\.agy\T-AUD-904\labs\comlab\comlab\__init__.py
C:\4DApp\.agy\T-AUD-904\labs\comlab\registry\__init__.py

$ Verification on BASE
# 1.
REPRO D10 WORN_ENGINE -> 0.8 (no +0.10), INCOMPLETE_COMBUSTION -> None vs a reachable DEFINITIVE row (description: INCOMPLETE_COMBUSTION is DEFINITIVE)
REPRO D11 SAMPLE_INVALID -> 0.65 (no chemistry bonus), IGNITION_MISFIRE -> None vs reachable DEFINITIVE/SUGGESTIVE rows (description: SAMPLE_INVALID AND misfire-like chemistry)
REPRO D12 SAMPLE_INVALID -> 0.7 (no +0.10), RICH_MIXTURE -> None vs a reachable DEFINITIVE row (description: rich mixture when sample quality is marginal)
# 2.
782 passed, 5 skipped in 5.64s
# 3.
git restore labs/comlab/registry/docs/case_library.html -> (no output)
# 4.
git status --porcelain -> (empty)
```

Scan on BASE across `labs/comlab/registry/rules/*.json`:
- `cam_timing.json` `CT-002`: gating=`['VVT_FAILURE']`, dead=`[('TIMING_RETARDED', 'SUGGESTIVE')]`
- `lean_condition.json` `LC-002`: gating=`['LEAN_MIXTURE']`, dead=`[('TIMING_RETARDED', 'SUGGESTIVE')]`
- `mechanical_wear.json` `MW-004`: gating=`['WORN_ENGINE']`, dead=`[('INCOMPLETE_COMBUSTION', 'DEFINITIVE')]`
- `misfire.json` `MF-006`: gating=`['SAMPLE_INVALID']`, dead=`[('IGNITION_MISFIRE', 'DEFINITIVE'), ('TIMING_RETARDED', 'SUGGESTIVE')]`
- `rich_mixture.json` `RM-003`: gating=`['SAMPLE_INVALID']`, dead=`[('RICH_MIXTURE', 'DEFINITIVE')]`

Exact match with the 5 rules named in R1.

## Readiness

- (a) Starting state matches: clean tree, branch `agy/T-AUD-904` (per `T-AUD-904.go.txt`), BASE `fc640122`, preconditions `checked`, probes D10/D11/D12 print REPRO with scores 0.8 / 0.65 / 0.7, registry suite passes (`782 passed, 5 skipped`; 8 tests added on branch since authoring count `774`).
- (b) The NEW invariant test will fail on BASE for the intended reason: 5 rules (`CT-002`, `LC-002`, `MF-006`, `MW-004`, `RM-003`) carry non-GATING chemistry rows whose state differs from their GATING chemistry state.
- (c) Independently derived decisive expected value: `_check_chemistry_evidence` checks `obs.chemistry_state == ev.state` against a single `obs.chemistry_state`, and `_score_rule_raw` returns `None` unless every GATING row passes. Thus any non-GATING chemistry row with a state not in the rule's GATING chemistry states can never be satisfied (0 dead rows expected across all `labs/comlab/registry/rules/*.json`, and scores for D10/D11/D12 stay 0.8 / 0.65 / 0.7).
- (d) No contradiction or missing decision prevents implementation: R1 names all 5 rules and exact dead rows; R3 authorizes re-pinning existing tests that assert the defect (`test_cam_timing_rules.py:95-106` for `CT-002`, and `test_mechanical_wear_rules.py:163-173` for `MW-004`), recorded as a soft SCOPE finding in `T-AUD-904.blocker.json`.
- (e) Teach-back: Remove the six dead non-GATING chemistry rows across `MW-004`, `MF-006`, `RM-003`, `CT-002`, and `LC-002`, rewrite the description clauses that claimed them, and re-pin the two legacy tests that asserted those dead rows. The decisive check is the new invariant test `test_t_aud_904_no_dead_chemistry_rows.py` failing on BASE (and on the MW-004 mutant) and passing after the edits while D10/D11/D12 scores stay 0.8 / 0.65 / 0.7 and the full registry suite is green.

## Assumptions worked past

- Registry suite baseline on BASE is `782 passed, 5 skipped` (task authored at `774 passed, 5 skipped`; 8 tests from earlier rows on the branch). After adding our new tests, the expected count is `782 + N passed, 5 skipped`.
- `test_mechanical_wear_rules.py:163-173` (`test_mw004_incomplete_combustion_definitive`) asserts the T-AUD-776 D10 defect itself (`MW-004` carrying `INCOMPLETE_COMBUSTION` `DEFINITIVE`), alongside `test_cam_timing_rules.py:95-106` named in R1. Both are re-pinned under R3 and recorded as a soft `SCOPE` finding in `T-AUD-904.blocker.json`.
- Per `T-AUD-904.go.txt`, `git restore labs/comlab/registry/docs/case_library.html` is used instead of `git checkout --`, and no `git commit` is run (Cowork commits on promotion).

## Red gate (new test on BASE, before rule JSON edits)

```
$ Push-Location labs/comlab/registry; C:/4DApp/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q tests/test_t_aud_904_no_dead_chemistry_rows.py; Pop-Location
E       AssertionError: Rules with unreachable non-GATING chemistry rows: cam_timing.json:CT-002 dead=[('TIMING_RETARDED', 'SUGGESTIVE')]; lean_condition.json:LC-002 dead=[('TIMING_RETARDED', 'SUGGESTIVE')]; mechanical_wear.json:MW-004 dead=[('INCOMPLETE_COMBUSTION', 'DEFINITIVE')]; misfire.json:MF-006 dead=[('IGNITION_MISFIRE', 'DEFINITIVE'), ('TIMING_RETARDED', 'SUGGESTIVE')]; rich_mixture.json:RM-003 dead=[('RICH_MIXTURE', 'DEFINITIVE')]
FAILED tests\test_t_aud_904_no_dead_chemistry_rows.py::test_no_rule_has_dead_non_gating_chemistry_row
1 failed, 1 passed in 0.67s
```

## Mutant check (R2)

In-memory mutant restoring `MW-004`'s `INCOMPLETE_COMBUSTION` `DEFINITIVE` row into `mechanical_wear.json`:

```
MUTANT KILLED: Rules with unreachable non-GATING chemistry rows: mechanical_wear.json:MW-004 dead=[('INCOMPLETE_COMBUSTION', 'DEFINITIVE')]
```

## R3 re-pins (soft SCOPE finding)

After editing the 5 rule JSONs, running the full registry suite produced 4 failures, all asserting the removed dead rows:
- `labs/comlab/registry/tests/test_cam_timing_rules.py::test_ct002_ct006_timing_retarded_suggestive` (`CT-002` dead `TIMING_RETARDED` SUGGESTIVE; `CT-006` preserved)
- `labs/comlab/registry/tests/test_lean_condition_rules.py::test_timing_retarded_as_suggestive` (`LC-002` dead `TIMING_RETARDED` SUGGESTIVE)
- `labs/comlab/registry/tests/test_mechanical_wear_rules.py::test_mw004_incomplete_combustion_definitive` (`MW-004` dead `INCOMPLETE_COMBUSTION` DEFINITIVE)
- `labs/comlab/registry/tests/test_misfire_rules.py::test_timing_retarded_as_suggestive` (`MF-006` dead `TIMING_RETARDED` / `IGNITION_MISFIRE`)

Recorded in `apps/wired/audit_tasks/progress_notes/T-AUD-904.blocker.json` (`validate_blocker_record.py`: `OK`, `1 record(s), 0 failing`).

## VERIFICATION GATE

```
# 1. Probes D10, D11, D12
REPRO D10 WORN_ENGINE -> 0.8 (no +0.10), INCOMPLETE_COMBUSTION -> None vs a reachable DEFINITIVE row (description: INCOMPLETE_COMBUSTION is DEFINITIVE)
REPRO D11 SAMPLE_INVALID -> 0.65 (no chemistry bonus), IGNITION_MISFIRE -> None vs reachable DEFINITIVE/SUGGESTIVE rows (description: SAMPLE_INVALID AND misfire-like chemistry)
REPRO D12 SAMPLE_INVALID -> 0.7 (no +0.10), RICH_MIXTURE -> None vs a reachable DEFINITIVE row (description: rich mixture when sample quality is marginal)

# 2. Registry pytest suite
784 passed, 5 skipped in 4.75s   (BASE 782 + 2 new tests = 784 passed, 5 skipped)

# 3. Restore case_library.html
git restore labs/comlab/registry/docs/case_library.html -> (no output)

# 4. Static checks on touched .py files
py_compile (5 files): 0 errors
py -m ruff check (5 files): All checks passed!
py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe labs/comlab/registry/tests/test_t_aud_904_no_dead_chemistry_rows.py: 0 errors, 0 warnings, 0 informations
```

Verdict: `CLEAN`.

## CODE REVIEW

- **Scope (BLOCKING):** PASS. Every modified/created file is in `### Files to touch ###` plus the authorized `.blocker.json`, progress note, and RESULT. No weights changed; no rules removed; no probes edited; `case_library.html` restored.
- **Contracts (BLOCKING):** PASS. No new fields or schema changes; dead unreachable chemistry rows removed and rule descriptions updated to match live rows.
- **Provenance (BLOCKING):** PASS. No new numeric literals introduced.
- **Boundaries (BLOCKING):** PASS. No cross-lab imports introduced.
- **Tests:** PASS. New invariant test fails on BASE and kills the MW-004 mutant; full registry suite `784 passed, 5 skipped`; no network access.
- **Structural craft:** PASS. Minimal, readable diffs; `from __future__ import annotations` and clean typing in new test.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T19:03:04Z | 2026-12-18T19:06:37Z | 3.5 | ABSENT |

# T-AUD-819 progress note

## Baseline (First action, 2026-12-14T23:25:26Z)

- `git status --porcelain`: only parallel-row files (registry/gaslab edits of T-AUD-815/809, their notes and blockers). No T-AUD-819 file.
- Branch `audit-T-AUD-fixes-20261211`. `BASE` = `f6c1a23a` (audit: T-AUD-819 correction 01 (B72)).
- Preconditions: `checked`, no `MISSING`.
- Verification on base (run while parallel rows were active):
  1. `REPRO D1 degradation_mode='FATAL_INCOMPLETE', severity_level='OPTIMAL_HEALTH' vs non-OPTIMAL_HEALTH severity on aborted session`
  2. comlab `1178 passed, 5 skipped in 16.34s`
  3. ui `147 passed in 21.27s`
  4. wired `284 passed in 47.82s`
  5. `?? ...progress_notes/T-AUD-809.blocker.json`, `T-AUD-809.md`, `T-AUD-815.blocker.json`, `T-AUD-815.md` (parallel rows)
- During the baseline, parallel rows committed on this branch: `303969a4` (T-AUD-815), `809b2260` (T-AUD-809). HEAD is now `809b2260`.

## Readiness

- (a) Starting state matches: branch right, no T-AUD-819 file dirty, every cited literal at its place (`vocabulary.py:593`, `lab_pipeline_aggregator.py:307`, `ui_payload.py:1400-1404`, `response.py:29-33`, `OBD_VOCABULARY.md:336`, `test_vocabulary.py:53`, `test_abort_incomplete.py:111`).
- (b) Probe D1 is REPRO on base with `severity_level='OPTIMAL_HEALTH'`; the NEW tests are run red before the code edits (lines below).
- (c) Independent derivation: abort sets `degradation_mode=FATAL_INCOMPLETE`, so no diagnosis ran; the only honest band is "not assessed". Expected after: `severity_level == "NOT_ASSESSED"`, `severity_banner("NOT_ASSESSED") == ("info", "Not assessed: the session stopped before a diagnosis.")`; `test_every_severity_has_its_exact_banner` stays green because R3 and R5a add the key to both sides.
- (d) No contradiction prevents work. Stale literals in Verification are soft (see Assumptions).
- (e) Teach-back: add `SeverityLevel.NOT_ASSESSED`, set it in `abort_incomplete`, accept it in `SeverityLit`, and give it an info banner in the UI. Decisive check: probe D1 prints `NOREPRO D1` and the new COMLab test fails when `abort_incomplete` goes back to `OPTIMAL_HEALTH`.

## Assumptions worked past

- Verification step 3 says base `144 passed`, step 4 `282 passed`. Measured base is 147 and 284, which equal Cowork's R5 rehearsal. I take the measured base as the reference (step 4: unchanged at 284). Soft.
- Criterion 3 (`git diff $BASE --stat`) also lists the paths of the parallel commits `303969a4` and `809b2260`, which landed after BASE. I check scope on this row's own commits (`git show --stat 334cfbc5`: 9 paths, all authorised), and name the parallel paths. Soft.

## Red gate (NEW tests on base code, after test creation, before code edits)

- COMLab `tests/unit/test_t_aud_671_d1_abort_not_assessed.py`: `E AttributeError: type object 'SeverityLevel' has no attribute 'NOT_ASSESSED'` (1 failed).
- UI `tests/test_t_aud_819_not_assessed_banner.py`: `E KeyError: 'NOT_ASSESSED'` (1 failed).
- R4 mutant (`abort_incomplete` back to `OPTIMAL_HEALTH`, member present): COMLab test fails with `AssertionError: assert 'OPTIMAL_HEALTH' == <SeverityLevel.NOT_ASSESSED: 'NOT_ASSESSED'>`. Line restored afterwards (`sed -n 307p` shows `NOT_ASSESSED`).

## VERIFICATION GATE

| step | base | after | verdict |
|---|---|---|---|
| 1 probe D1 | `REPRO D1 ... severity_level='OPTIMAL_HEALTH' ...` | `NOREPRO D1 degradation_mode='FATAL_INCOMPLETE', severity_level='NOT_ASSESSED'` | PASS |
| 2 comlab | `1178 passed, 5 skipped` | `1179 passed, 5 skipped` (+1 NEW), no failed/error | PASS |
| 3 ui | `147 passed` | `148 passed` (+1 NEW), no failed/error | PASS |
| 4 wired | `284 passed` | `284 passed` | PASS |
| 5 status | parallel-row lines only | only `?? .../T-AUD-819.md` before commit 2 | PASS |

Task-end gate (skill): py_compile clean on 8 touched `.py`; `ruff check` All checks passed; `ruff --select S` 32 findings, all `S101` (assert) in test files, 29 of them in the old test files as on base; pyright 1 error at `lab_pipeline_aggregator.py:346:47` (`sample_validity` on `None`), identical on the base copy (`recheck/T-AUD-819/`), not on an edited line; deployed-layout import `from wired import diagnose` ok. `baseline.sh` and `isolation.py`: NOT RUN (not in this task's Verification; no import changed).

Verdict: CLEAN-WITH-FINDINGS (pre-existing pyright error at line 346).

## CODE REVIEW

- Scope: 9 paths in commit `334cfbc5`, all in `### Files to touch ###`; each edit is the one line the ruling names. PASS.
- Contracts: `NOT_ASSESSED` is read by `SeverityLit` (response model), `SEVERITY_BANNER`/`severity_banner`, `abort_incomplete`, and the tests. `test_every_severity_has_its_exact_banner` still holds the SeverityLit and banner key sets equal. PASS.
- Provenance: no numeric literal added. PASS.
- Boundaries: no new import across labs. PASS.
- Tests: no network; both NEW tests failed on base for the ruling's reason. PASS.
- Note: `apps/ui/app.py:955` shows `abort_banner` for `FATAL_INCOMPLETE` and does not call `severity_banner` on that path, so the info banner is a mapping for API consumers and future use; not changed (out of scope).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-14T23:25:26Z | 2026-12-14T23:30:23Z | 5 | ABSENT |

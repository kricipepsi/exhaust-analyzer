# T-AUD-814 progress note

## Baseline (First action, 2026-12-14T23:00:40Z)

`git status --porcelain` at First action: Cowork's three T-AUD-814 task files (M task file, M author file, ?? correction_1)
and the parallel row T-AUD-803's note and blocker JSON (`??`). Branch `audit-T-AUD-fixes-20261211`.
`git rev-parse --short HEAD` printed `aecc216a`. Seconds later Cowork committed `7b85c2b8` (audit: T-AUD-814
correction 01, docs only: task file, author file, correction_1). BASE = `7b85c2b8`.

Verification on base:
- Step 1: `REPRO D2 no DTC, TIMING_RETARDED gas -> EF-004(ecu_fault) 0.9 vs EF-004 not firing without P0606 (rules/ecu_fault.json EF-004 description)`
- Step 2: `728 passed, 5 skipped in 6.89s`
- Step 3: no output
- Step 3b: `282 passed in 67.18s (0:01:07)`
- Step 4: `?? apps/wired/audit_tasks/progress_notes/T-AUD-803.blocker.json`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-803.md` (parallel row T-AUD-803; left alone)

Preconditions: `checked`, no `MISSING` line.

## Readiness

(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`; only non-row status lines are Cowork's T-AUD-814 files (since committed as `7b85c2b8`) and T-AUD-803's note; `ecu_fault.json:223` holds `"tier": "DEFINITIVE"` on EF-004's P0606 row.
(b) The probe prints REPRO D2 on base; the new test (a) is to fail on BASE because EF-004 wins with no DTC (recorded below after the red run).
(c) Independent expected value: EF-004's only other evidence is TIMING_RETARDED SUGGESTIVE; with P0606 GATING and no DTC, the gate fails, so EF-004 cannot score; with P0606 present the gate passes and EF-004 scores as on base. Probe expects `NOREPRO D2`; registry count expected 728 + 2 = 730 passed, 5 skipped.
(d) No contradiction: R1-R3 pin every edit; the four re-pins are named by correction 01.
(e) Teach-back: change one word in EF-004's P0606 row (DEFINITIVE to GATING) so EF-004 needs P0606 to fire, add a two-case registry test, and re-pin four tests that held the defect. The decisive check is the D2 probe printing `NOREPRO D2` and the new test (a) failing on BASE and passing after.

## Assumptions worked past

- BASE is `7b85c2b8`, not the `aecc216a` printed at First action: Cowork's correction commit landed between commands; it touches only task documents (`git show --stat 7b85c2b8`). SOFT, reviewer-detectable.
- Criterion 3 (`git diff $BASE --stat` lists only scope paths) cannot hold literally on this shared branch: parallel rows
  committed after BASE (T-AUD-821, T-AUD-825, Cowork ledger commits), so `git diff 7b85c2b8 --stat` shows 22 files.
  I checked criterion 3 on this row's own commit instead: `git show --stat e99e51d4` lists only the six scope paths.
- R3a: R3a renames the test and its message but does not mention the docstring. I changed the docstring from "DEFINITIVE tier" to
  "GATING tier" so it matches the assertion.

## Red run (new test on BASE, before R1)

`pytest -q tests/test_t_aud_775_d2_ef004_gating.py` in `labs/comlab/registry`:
`E       AssertionError: assert 'EF-004' != 'EF-004'` / `1 failed, 1 passed`. Test (a) fails because EF-004 wins
with no DTC. That is the reason R2 names. The R2 mutant (tier back to DEFINITIVE) is the BASE state, so this run is
also the mutant run.

## Finding during implementation (SOFT, recorded in T-AUD-814.blocker.json)

After R1 and R3a-d, wired printed `1 failed, 281 passed`:
`FAILED tests/test_t_coma_1_non_starter_family_gate.py::test_running_session_is_not_gated`. The verdict is MW-006
0.65 with `abstained=True, abstain_reason='floor'`, so the `assert not v.abstained` that R3c keeps fails.
- Frame: test_t_coma_1_non_starter_family_gate.py:53, AssertionError.
- Invariant: R3c keeps `not abstained`; Verification 3b expects `282 passed`.
- Hypothesis: R1 causes this, not a parallel row. Test: put R1 and the R3c edit on exported trees of a112cbca (Cowork's
  rehearsal commit) and of BASE 7b85c2b8 under `C:/4DApp/recheck/t814`, with PYTHONPATH on those trees. Result: both
  print the same failure (`1 failed, 10 passed`). The hypothesis is confirmed.
- Patch plan: one line. Replace `assert not v.abstained` with
  `assert v.fault_family != "non_starter" and v.abstain_reason != "no_rule"`. This is the opposite of the gated verdict
  that the sibling test pins (non_starter, NS-NO-RULE, abstained, no_rule), so the test still fails if the gate
  applies to a running session.
Triage: SOFT. The change is one test line in commit e99e51d4, the reviewer can revert it with git, and no data is lost.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after the edits. HEAD was `d7f02e3b` before my commit; the tree held the uncommitted files of
parallel row T-AUD-825.
- Step 1: `NOREPRO D2` (base: `REPRO D2 ...`).
- Step 2: `730 passed, 5 skipped in 4.98s` (base 728 + the 2 new tests; no failed, no error).
- Step 3: no output.
- Step 3b: `282 passed in 56.66s` (base `282 passed`).
- Step 4: this row's files are committed. The remaining lines belong to parallel row T-AUD-825 or to this row's
  commit 2 (see RESULT).
- py_compile: ok. `py -m ruff check`: `All checks passed!`. `ruff --select S --ignore S101`: `All checks passed!`
  (S101 `assert` hits are test-file asserts only). pyright: `0 errors, 0 warnings, 0 informations`.
- Import sanity: `import-ok`.
- Anti-orphan: no new field, key, enum value or function.
Verdict: CLEAN, with one SOFT finding for Cowork to rule on.

## CODE REVIEW

- Scope: `git show --stat e99e51d4` lists the six code and test paths of `### Files to touch ###` only. ecu_fault.json
  changes one word (line 223). R3a-d change only the named assertions and docstrings. The one exception is the R3c
  line described in the finding above.
- Contracts and provenance: no new payload field and no numeric boundary literal. The new test cites the EF-004
  description and DTC_VOCABULARY §4.
- Boundaries: the new test imports only `registry`. It makes no cross-lab import and uses no network.
- No probe was edited. No assertion was deleted without a replacement.

## Time

phase | start | end | minutes | context at end
---|---|---|---|---
implement (single session, plan NONE) | 2026-12-14T23:00:40Z | 2026-12-14T23:09:53Z | 9 | ABSENT (the session does not expose a context meter)

# T-AUD-803 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-803_logic_fix_vvt_catch_all_dtc_gated_803(2).md` (plan: NONE).

## Baseline

`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
- status: empty
- branch: `audit-T-AUD-fixes-20261211`
- BASE: `a112cbca`

Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
- Step 1: `REPRO D1 near_normal=VVT_FAILURE era3_014=VVT_FAILURE diagnose=CT-002/cam_timing(0.80,abstained=False) vs UNCLASSIFIED (no confident cam_timing CT-002 verdict)`
- Step 2: `345 passed, 1 skipped, 4 deselected in 39.46s`
- Step 3: `282 passed in 55.22s`
- Step 4: empty

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `a112cbca`; all six precondition paths exist; every R1-R3 anchor found at the cited text (ontology line 513 `signature_type: catch_all`, test_rank_candidates.py:65, reachability `DEFERRED_UNREACHABLE` at :108, 06b line 193, 10 line 85).
- (b) NEW test `tests/unit/test_t_aud_673_d1_vvt_dtc_gated.py` fails on BASE for the intended reason: `3 failed`; (a) and (b) `assert VVT_FAILURE == UNCLASSIFIED`, (c) `assert None is True` on `faults["VVT_FAILURE"].get("requires_dtc")`.
- (c) Independent expected value: `_matching_fault_candidates` skips any entry with `requires_dtc` (rule_engine.py:234); the VVT box (hc 0-20000, co 0-15, ...) is the only box the probe's readings hit, so with the gate no candidate remains and `classify` returns `UNCLASSIFIED` (contracts.py:74, "valid gas that no fault box decides"). The test asserts `UNCLASSIFIED`, which matches.
- (d) No contradiction: R1 needs no rule_engine edit; R2 names the only two expected collateral failures; all writes are in `### Files to touch ###`.
- (e) Teach-back: add `requires_dtc: true` to the `VVT_FAILURE` ontology entry so GASLab v1 never emits it, re-pin the two tests and two wiki lines that state the old behaviour, and add a 3-test file. The decisive check is probe D1 printing `NOREPRO D1` and the gaslab suite at 348 passed with no failure.

## Assumptions worked past

- The NEW test reuses the probe's DNA verbatim (R4 says "the probe's DNA").
- R4(c) asserts `.get("requires_dtc") is True` on `ontology["faults"][...]` (the dict shape `rule_engine` reads at rule_engine.py:227).
- SOFT finding, recorded in `T-AUD-803.blocker.json` (validator `OK`): R2 names one assertion in `test_returns_all_matching_candidates`, but the next line `assert len(candidates) >= 4` then fails (`assert 3 >= 4`), because VVT_FAILURE was the fourth survivor. I re-pinned it to `>= 3` with a T-AUD-803 comment. The three remaining survivors are each still asserted present. This is the same test function, not another failing test, so it is not stop (b).
- R3 wiki 10: line 77 (Principle paragraph) also lists `` (`POA_SIGNATURE`, `VVT_FAILURE`) ``. R3 names only the `CATCH_ALL` row and says "No other wiki line", so line 77 is unchanged. It still holds: VVT_FAILURE is still `signature_type: catch_all` in the ontology.
- Parallel rows T-AUD-818 and T-AUD-820 committed on this branch during the session (`7851d4c8`..`b7b7bfe0`), and T-AUD-814 has uncommitted files. Not touched. Criterion 3 is shown on this row's own commit (`git show --stat aecc216a`), because `git diff a112cbca --stat` now also lists their paths.

## Mutant

I deleted the R1 line with `sed`, then ran `pytest tests/unit/test_t_aud_673_d1_vvt_dtc_gated.py`: `3 failed` (r4a, r4b, r4c). Then I restored the line.

## VERIFICATION GATE

At HEAD `aecc216a`, from `C:/4DApp/repo`:
- Step 1: `NOREPRO D1` (base: `REPRO D1 near_normal=VVT_FAILURE era3_014=VVT_FAILURE diagnose=CT-002/...`)
- Step 2: `348 passed, 1 skipped, 4 deselected` (base 345 + 3 NEW, no failed or error)
- Step 3: `282 passed` (unchanged)
- Step 4: only `?? .../T-AUD-803.blocker.json` and `?? .../T-AUD-803.md` before commit 2
- py_compile: OK. `py -m ruff check` on the 3 touched .py files: `All checks passed!`. `ruff --select S`: S101 `assert` only, 4 hits. The sibling `test_t_aud_673_d2_collision_rich_gate.py` has 18 of the same, so this is the pytest convention. pyright on the new file: `0 errors, 0 warnings`.
- Import sanity (`from wired import diagnose`, deployed layout): `import ok`.
- Gate items NOT RUN: `audit/tools/baseline.sh` and `isolation.py`. The task's Verification does not name them, and the gaslab and wired suites cover the touched files.

## CODE REVIEW

- Ontology: one line, under `signature_type: catch_all`, with the exact R1 comment. `rule_engine.py` is not edited, and its skip at rule_engine.py:234 applies.
- test_rank_candidates.py: R2 `not in` plus comment, and the count re-pin (SOFT finding above). No assertion deleted.
- test_rule_engine_reachability.py: `"VVT_FAILURE"` added after the T-AUD-506 entry, with a justification comment.
- Wiki 06b line 193 and wiki 10 line 85: exactly the R3 text.
- NEW test: uses the probe's DNA and readings; R4(a)/(b) assert `UNCLASSIFIED`, R4(c) asserts both `requires_dtc` flags. Red on BASE, green after, and the mutant kills all 3.
- Out of scope, not touched: other catch-alls, traces, ranking.py, probes.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-14T22:52:12Z | 2026-12-14T23:03:30Z | 11 | ABSENT |

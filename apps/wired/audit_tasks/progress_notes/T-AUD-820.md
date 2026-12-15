# T-AUD-820 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-820_logic_fix_reported_score_margin_820(2).md` (plan: NONE).

## Baseline

`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`:
no status line; `audit-T-AUD-fixes-20261211`; `a112cbca` (BASE).

Preconditions: `checked`, no `MISSING` line.

Verification on BASE:
1. `REPRO D7 abstained=False sibs=[('MF-001', 0.8), ('EL-001', 0.885)] vs abstained=True (margin 0.90-0.885=0.015<=0.02) and descending sibling order`
2. `1150 passed, 5 skipped in 21.02s`
3. `282 passed in 57.33s`
4. (empty)

## Readiness

- (a) Starting state matches: clean tree, branch `audit-T-AUD-fixes-20261211`, BASE `a112cbca`, probe REPRO, counts as the task states.
- (b) The NEW tests fail on BASE for the ruled reason: see `## Red gate` below.
- (c) Derived by hand: scored order by ranking score is LC 0.90, MF 0.89 (cap 0.80, reported 0.80), EL 0.885. BASE breaks at MF: 0.90 - 0.80 = 0.10 > 0.02, no abstain. Max reported over non-winner families = 0.885: 0.90 - 0.885 = 0.015 <= 0.02, abstain "margin". Siblings by reported desc: EL 0.885, MF 0.80. The tests assert these values.
- (d) No contradiction. `_build_v2_differential_siblings()` keeps its dedupe and 5-cap; it walks the rules in reported order (stable sort, so ties keep ranking order).
- (e) Teach-back: the router's margin abstention compares the winner with the highest reported (capped) score of any other-family rule, and the sibling list is ordered by reported score, descending. The decisive check is probe D7 printing `NOREPRO D7` and the new unit test (abstained=True; siblings `[EL-001, MF-001]`).

## Assumptions worked past

- Verification steps 2 and 3 carry `timeout 600`; AGENTS.md caps a command at 5 minutes. I ran them with `timeout 280`. Both suites finish in under 60 s, so the result is the same.
- "Raw score" mutant for R1 read as: the rival chosen by ranking `score` (the BASE first-hit break, or `max` keyed on `score`). The literal mutant (raw `score` value in the margin) is already killed by `test_t_aud_364_router_ceiling.py::test_siblings_and_abstain_use_capped_runner_up`; I add no duplicate.

## Red gate

On BASE (`cd labs/comlab && pytest -q tests/unit/test_t_aud_671_d7_reported_margin.py`): `2 failed`.
- (a) `AssertionError: assert False is True` on `verdict.abstained`: the loop broke on MF-001 (first rival by ranking score, reported 0.80).
- (b) `AssertionError: assert ['MF-001', 'EL-001'] == ['EL-001', 'MF-001']`: siblings in ranking-score order.

## Change

- `fault_atlas_router.py` margin loop (R1): no `break`; keeps the maximum `_reported_score` over rules that are not the winner and not in the winner family.
- `_build_v2_differential_siblings()` (R2): walks `sorted(scored_rules, key=_reported_score, reverse=True)`. The sort is stable, so ties keep ranking order. The dedupe and the 5-sibling cap are unchanged.
- Rejected: sorting `scored_rules` in place. That would change the shared list's ranking order for every other reader; `sorted()` is local to the sibling build.

## Mutants (`C:/4DApp/recheck/t820_mut.py`, file restored after each)

- sibling sort keyed on raw `score`: `1 failed, 1 passed` (b fails).
- margin rival = first by ranking score (BASE behaviour): `1 failed, 1 passed` (a fails).
- raw `score` value in the margin: already killed by `test_t_aud_364_router_ceiling.py::test_siblings_and_abstain_use_capped_runner_up`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `84e35814`:
1. `NOREPRO D7 abstained=True sibs=[('EL-001', 0.885), ('MF-001', 0.8)]` (BASE: REPRO).
2. `1152 passed, 5 skipped in 15.02s` (BASE 1150 + 2 NEW; no failed, no error).
3. `282 passed in 63.93s (0:01:03)` (unchanged).
4. No line for this row's code or test files. Parallel-row lines (not mine, untouched): `apps/ui/app.py`, `apps/ui/ui_payload.py`, `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`, `labs/gaslab/tests/unit/test_rank_candidates.py`, `labs/gaslab/tests/unit/test_rule_engine_reachability.py`, `labs/gaslab/wiki/06b_fault_atlas_valvetrain_egr_combustion.md`, `labs/gaslab/wiki/10_limited_scope_confidence.md`, `apps/ui/tests/test_t_aud_780_d5_symptom_without_dna.py`, `labs/gaslab/tests/unit/test_t_aud_673_d1_vvt_dtc_gated.py`, progress notes / results of T-AUD-803, 814, 818. My note and RESULT go in commit 2.

Verdict: CLEAN.

## CODE REVIEW

- py_compile: OK on both files. `py -m ruff check`: All checks passed. pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.
- `ruff --select S`: 6 × S101 (`assert`) in the new test file only. This is the existing test convention: `test_t_aud_671_d4_nofault_margin.py` gives 9 S101. The router file has no S finding.
- Import sanity (deployed layout): `import ok`.
- Scope: `git diff a112cbca HEAD --stat` lists only `fault_atlas_router.py` (9 lines) and the NEW test. No new name, field or constant (anti-orphan: n/a). No new numeric literal in production code.
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-14T22:52:12Z | 2026-12-14T22:57:00Z | 4.8 | ABSENT |
| note, RESULT → finish | 2026-12-14T22:57:00Z | 2026-12-14T22:57:48Z | 0.8 | ABSENT |
| total | 2026-12-14T22:52:12Z | 2026-12-14T22:57:48Z | 5.6 | ABSENT |

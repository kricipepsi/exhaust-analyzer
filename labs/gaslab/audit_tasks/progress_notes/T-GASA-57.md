# T-GASA-57 progress note

BASE_RUN: 20261210_174834
BASE: 7356fb35

## Baseline (First action, 2026-12-10)
- `git status --porcelain`: empty. Branch `audit-T-GASA-57`. `git rev-parse --short HEAD` = `7356fb35`.
- `git grep -n "_rich_co_ceiling" -- labs/gaslab/gaslab/`: 4 lines (resolution.py:100 def, resolution.py:407 caller, rule_engine.py:16 import, rule_engine.py:395 caller) = P0.
- Preconditions: `checked`, no MISSING.
- Step 1 (gaslab): `286 passed, 2 skipped, 4 deselected in 12.88s`.
- Step 2 (apps/wired): `209 passed in 9.99s`.
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`; `group=gaslab candidates 188 covered claims 191`; `group=rest candidates 406 covered claims 447`; `group=vinlab candidates 122 covered claims 122`.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 143, DESIGN_PARAMETER 508, OPEN 1122, PARTLY 314`.
- Base v7 run `20261210_174834`: fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5 (= P2).

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-GASA-57`, HEAD `7356fb35`, the four P0 lines, baselines as the task states.
- (b) The renamed test is run on the base before the code edit (red gate); its result is recorded below under Red gate.
- (c) Independent expected value: with the override gone the CAM_MAP floor is `_CAM_MAP_CO_FLOOR_2500 = 1.5` (resolution.py:96). CO 1.8 >= 1.5 keeps CAM_TIMING_RETARDED_MAP; CO 1.0 < 1.5 drops it. On the base, `co_high_idle=2.0` at HIGH makes the floor 2.0, so CO 1.8 drops (test fails); `co_high_idle=0.3` makes the floor 0.3, so CO 1.0 survives (test fails). The test asserts `["CAM_TIMING_RETARDED_MAP"]` and `[]`. Match.
- (d) No contradiction prevents implementation. One SOFT finding (below, and `T-GASA-57.blocker.json`): R4's rule-7 text omits a second confidence reader. I apply the ruled text verbatim.
- (e) Teach-back: delete `_rich_co_ceiling` so the CAM_MAP rich-CO floor is always the 1.5 % signature constant in both resolution.py and rule_engine.py, rewrite the CHI-1 test to prove `co_high_idle` never moves it, and align the two vocabularies and the registers. The decisive check is the renamed test red on base and green after, with the gaslab and wired suites green and the v7 corpus unchanged (`changed 0 compared 314`).

## Assumptions worked past
- SOFT (CONTRADICTION, recorded in `T-GASA-57.blocker.json`): R4 makes GAS_VOCABULARY rule 7 say confidence "is read only by the ranking ceiling clamp (`ranking.py`)". `rule_engine.py:139` (`_coc_adjust_normal_bounds`, called from `_matching_fault_candidates`, on the `process()` -> `classify` path) also reads `dna.confidence` for the `target_lambda_v112`/`co_low_idle` overrides. Chosen: apply the ruled text verbatim (difficulty 2, R4 is binding); Cowork can correct the one line. Pre-existing and not touched: §11 line 487 says those two overrides apply "at any confidence", while the code gates them on HIGH (T-GASA-6).
- `labs/gaslab/gaslab/__pycache__/` exists from before; it is ignored by git and I do not touch it.
- SOFT (UNSATISFIABLE, found after first edit): criterion 2's `git grep -n "_rich_co_ceiling" -- labs/gaslab/` hits 28 files outside the write scope (PROGRESS.md, old task files and notes, ADR/DLD/LLD, graph artefacts). Chosen: criterion 2 is read as `labs/gaslab/gaslab` + `labs/gaslab/tests`, which print nothing. ADR_GASLab.md:252/270, DLD_GASLab.md:240 and LLD_GASLab.md:253 now describe removed behaviour; left for Cowork.
- SOFT (UNSATISFIABLE): R6 "update any claim on a CHANGED line to the new literal". Wiki claims W1352 (C1083, line 487) and W1354 (C1085, line 493) claim `2500 rpm`; R4's new text has no 2500 on either line, so there is no new literal. Chosen: left both claim rows unchanged; `facts.py check` stays OK. Cowork rules.
- Order: I wrote the R3 test before R1/R2 (red gate, skill rule). So P1's intermediate state (code edited, old test still present, 1 failure) was not produced; the red gate on the base stands in for it.

## Red gate
Base code (`7356fb35`), renamed test: `1 failed, 1 passed, 19 deselected` (`-k co_high_idle`); the failure: `co=1.8 >= floor 1.5, co_high_idle=2.0 ignored → CAM_MAP should survive, got []`. Probe on base: `(co_high_idle 0.3, co 1.0) -> ['CAM_TIMING_RETARDED_MAP']`, `(None, 1.0) -> []`, λ_high(co 1.0) = 0.9415 (in [0.85, 0.95]), so the second assertion depends on CO only. After the edit: `2 passed, 19 deselected`.

## VERIFICATION GATE
- Step 1: `286 passed, 2 skipped, 4 deselected in 11.06s` (no failed).
- Step 2: `209 passed in 8.04s`.
- Step 3 (run `20261210_175218`): fault_family 85, fault_code 149, state 7, confidence 112, perception_gap 75, demotion_note_contains 5 (= P2).
- Step 4: `changed 0 compared 314` (BASE_RUN `20261210_174834`).
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`; `gaslab 188/191`; `rest 406/447`; `vinlab 122/122`.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 143, DESIGN_PARAMETER 508, OPEN 1122, PARTLY 314` (unchanged from base).
- Step 7 after commit 3 `2e6d427e`: empty.
- Criterion 2 (code/tests): `git grep -n "_rich_co_ceiling" -- labs/gaslab/gaslab labs/gaslab/tests` prints nothing.
- Report-only `apps/ui`: `138 passed in 11.54s` (baseline 138).
- py_compile OK; `py -m ruff check` all passed; `ruff --select S`: code files clean, test file 33 S101 (pytest asserts), the same 33 on the base copy; pyright 0 errors on the 3 .py files; `from wired import diagnose` import OK.
- R6 dry runs: gaslab-code `moved 73 changed 0 gone 0 claims re-keyed 72 crosscheck rows 72`; wiki `moved 0 changed 3 gone 0 claims re-keyed 2` (C1083 :487, C1085 :493, C1135 :579 are all lines I edited, checked with `git show 7356fb35:labs/gaslab/docs/GAS_VOCABULARY.md | sed -n '<n>p'`). Both applied. `facts.py build`: every status count unchanged.

Verdict: CLEAN (in-scope gates pass), with three SOFT findings for Cowork (blocker JSON).

## CODE REVIEW
- Scope: changed lines are R1 (function deleted, comment's two override lines replaced by one, caller), R2 (import line in alphabetical order, caller), R3 (CHI-1 block, one test renamed and rewritten; fallback test unchanged), R4 (3 lines + 1 line; line counts 712/638 kept), R6 (resync tool output + GK0079/GK0184 in two CSVs via `csv`, LF kept). No other edits.
- Contracts/boundaries: no payload field change; no cross-lab import.
- Provenance: the floor's citation stays on `_CAM_MAP_CO_FLOOR_2500` (resolution.py:96); callers cite T-GASA-57.
- Anti-orphan: `_CAM_MAP_CO_FLOOR_2500` is read at resolution.py:390 and rule_engine.py:395. `dna` stays used in `_definitive_match` (lines 361, 372). `GasLabDnaView` stays used in resolution.py (ruff F401 clean).
- Mutants killed by the new test: override restored (2.0 -> 1.8 drops), floor read from `co_high_idle` at any confidence (0.3 -> 1.0 kept).
- Findings: none blocking. Stale design docs (ADR/DLD/LLD) and the rule-7 wording are recorded as SOFT findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action + baseline + implementation + verification | 2026-12-10T16:47:50Z | 2026-12-10T16:54:38Z | 7 | ABSENT |
| note, RESULT, commits 3-4 | 2026-12-10T16:54:38Z | 2026-12-10T16:55:36Z | 1 | ABSENT |
| total | 2026-12-10T16:47:50Z | 2026-12-10T16:55:36Z | 7.8 | ABSENT |

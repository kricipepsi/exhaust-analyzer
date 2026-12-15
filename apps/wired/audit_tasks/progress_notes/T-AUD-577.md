# T-AUD-577 progress note

BASE: a84d7c28
BASE_RUN: 20261212_140945

## Baseline (First action, 2026-12-12T13:09:03Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. HEAD `a84d7c28`.
- P0 at line 270, P1 at line 628, P2 at line 974 of `labs/comlab/registry/integration_shim.py` (1 match each).
- Preconditions: `checked`, no `MISSING` line.
- Step 1: `1084 passed, 5 skipped in 12.35s`. Step 2: `212 passed in 10.20s`.
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135).
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`.
- v7 base run: rc=0, folder `20261212_140945`.

## Readiness
- (a) Starting state matches: clean tree, branch and the three pinned lines as above; HEAD a84d7c28 = BASE.
- (b) Test fails for the intended reason: probe at BASE prints `C6 pend P0300 None` (the guard ignores pending codes) and `build [] NOATTR` (no `pending_dtcs` field), so NEW (a), (d), (e) fail on the base.
- (c) Decisive value derived independently: MF-001 on `_WEAK_GAS` scores 0.951 (two SUGGESTIVE rows, probe `W none 0.951`); with the C6 guard passed by the pending P0300, the score is the same raw 0.951, not the 1.0 of a confirmed P0300, because only the guard sees pending codes. Matches P3.
- (d) No contradiction: R1 names exact lines; Files to touch covers all writes. The header limit is 5 min per command, so I run the v7 suite with `timeout 290` in place of 600 (it takes about 1 min).
- (e) Teach-back: `_Observation` gets `pending_dtcs`, filled from `dtc_lab_output.pending_dtcs`, and only `_has_own_strong_evidence` merges it into `dtcs` for its positive DTC rows. The decisive check is NEW test (a): MF-001 under decisive C6 with only pending P0300 scores 0.951, while (b)/(c) pin that a pending code is not general DTC evidence.

## Assumptions worked past
- v7 suite timeout 290 s, not 600 s, to keep the AGENTS.md 5-minute command limit.
- `facts.py build` and step 6 fail on 9 `RULINGS.csv ... already ruled` lines (GK0075, W0457, W0485, W0566, W0580, W0651, W0802, W1568, W1594). These are exactly the 9 rulings added by the parallel Cowork commit `ac1bf3d4` (T-AUD-566, 14:10:55 +0100), which landed on this branch after BASE. Settled by `git diff a84d7c28 ac1bf3d4 -- labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv | grep -oE '^\+(W|GK)[0-9]+'` and by a build with the register CSVs stashed back to their pre-resync state: identical 10-line output (`diff` of the two sorted outputs printed nothing). `RULINGS.csv` is Cowork's (Out of scope), so I did not touch it. This is a runtime fact, not a spec defect, so I wrote no blocker JSON.
- `resync_register.py` prints no per-line MOVED output, only the totals. I took "only MOVED lines in integration_shim.py" from `git diff a84d7c28 --stat -- labs/comlab apps/wired/wired` (only `integration_shim.py` and the new test file) and `moved 55 changed 0 gone 0`.

## Signatures
- `_Observation.pending_dtcs: list[str]` (default `[]`). Read by `_has_own_strong_evidence` only.
- `_build_observation(payload: dict[str, Any]) -> _Observation`: unchanged signature; fills `pending_dtcs` from `dtc_lab_output.pending_dtcs`.
- `_has_own_strong_evidence(rule: Rule, obs: _Observation) -> bool`: unchanged signature; positive DTC rows see `dtcs + pending_dtcs`.
- Approach: the measured `variant.patch` as R1 writes it. Rejected: adding pending codes in `_check_dtc_evidence` (M3; R1 rules it out).

## Red gate (new tests on the base, before R1)
`3 failed, 2 passed`: (a), (d), (e) FAILED; (b), (c) passed (PINs).

## Mutants (each run once on the committed code, then `git restore`)
| mutant | change | failing test |
|---|---|---|
| M1 | P2 line restored | (a) `test_c6_decisive_keeps_mf001_with_pending_misfire_dtc` (1 failed, 4 passed) |
| M2 | guard returns True when `obs.pending_dtcs` is non-empty | (b) `test_c6_decisive_prunes_mf001_with_unrelated_pending_dtc` (1 failed, 4 passed) |
| M3 | `_check_dtc_evidence` reads `obs.dtcs + obs.pending_dtcs` | (c) `test_pending_dtc_is_not_general_dtc_evidence`, and also (a) (score 1.0 not 0.951) (2 failed, 3 passed) |
| M4 | builder adds pending codes to `dtcs` | (d) `test_build_observation_keeps_pending_apart_from_confirmed` (1 failed, 4 passed) |

## VERIFICATION GATE
- Step 1: `1089 passed, 5 skipped` (base 1084 passed, 5 skipped; +5 new tests). `case_library.html` restored.
- Step 2: `212 passed` (base 212 passed).
- Step 3: counts block printed; run `20261212_141444`. fault_family 57, fault_code 85, state 2, confidence 87, perception_gap 66, demotion_note_contains 5; the same as BASE_RUN.
- Step 4: `compared 314` only. P4 held.
- Step 5: four `CLAIMS OK` lines (comlab 745/795, gaslab 188/191, rest 406/447, vinlab 135/135).
- Step 6: `FAIL RULINGS.csv W1594: F0710 already ruled by GK0139` (last of 9). Cause: parallel commit `ac1bf3d4`, see Assumptions. Not this row's effect.
- Step 7: only untracked files of parallel rows: `apps/wired/audit_tasks/T-AUD-594_wikiaudit_open_slice1_594(2).md`, `apps/wired/audit_tasks/authoring/T-AUD-594.author.md`, `labs/gaslab/audit_tasks/wikiaudit/local_ruling/check_slice_566.py` (and this note before commit 3).
- R4: dry run `moved 55 changed 0 gone 0 claims re-keyed 42 crosscheck rows 30`; `--apply` the same. `facts.py build` wrote FACTS.csv and FACT_MEMBERS.csv byte-identical to HEAD: no status count changed (CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699 at baseline).
- Gates: py_compile OK; ruff OK; ruff S: only S101 on pytest asserts in the new test (the 568 suite has the same); pyright 0 errors; deployed-layout import OK; isolation `violations: 4`; anti-orphan: `pending_dtcs` read in `_has_own_strong_evidence`.

## CODE REVIEW
- Scope: diff vs BASE in `labs/comlab` and `apps/wired/wired` is `integration_shim.py` (+9 -1) and the new test file. Every line traces to R1/R2.
- Contracts: `pending_dtcs` already exists in the DTCLab payload (`comlab/schemas/ingestion.py:305`); its reader is `_has_own_strong_evidence`.
- Provenance: no new numeric literal in production code. Test thresholds copied from the 568 suite with their citations.
- Boundaries: no new import. `_Observation` stays frozen; `model_copy(update=...)` makes a copy, the input is not mutated.
- Verdict: CLEAN-WITH-FINDINGS (step 6 red for the cited parallel cause `ac1bf3d4`).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| single session (First action to finish line) | 2026-12-12T13:09:03Z | 2026-12-12T13:15:43Z | 6.7 | ABSENT (no context meter in this session) |

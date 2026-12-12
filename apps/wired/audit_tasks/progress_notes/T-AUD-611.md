# T-AUD-611 progress note

## Baseline
- First action: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; `BASE = 3aac9ffb`.
- P0, P1, P2, P4 match. P3: `test_gas_worn_piston_rings` at 440 matches; `test_gas_flat_cam` is at 470, not 469
  (soft STALE-ANCHOR, `T-AUD-611.blocker.json`).
- Preconditions: `checked`, no `MISSING`.
- Verification baseline: step 1 `1089 passed, 5 skipped in 10.21s`; step 3 four `CLAIMS OK` (comlab 745/795, gaslab
  188/191, rest 406/447, vinlab 135/135); step 4 `CLAIMS OK comlab/wiki candidates 512 covered claims 592` and
  `OK facts: 2079 facts, 3799 claims; ... CONFIRMED 469, CONTRADICTED 6, DESIGN_PARAMETER 760, OPEN 67, PARTLY 777`.

## Readiness
(a) Starting state matches the task (clean tree, named branch, BASE 3aac9ffb, pins match except P3's line number off by one, soft).
(b) The renamed tests must fail on the base on their profile/family assert: the base emits WORN_PISTON_RINGS/mechanical_wear and FLAT_CAM/cam_timing.
(c) Derived by hand: test 1 ΔHC = 180-15 = +165, Δλ = 1.005-1.014 = -0.009 < +0.05, so after R1 profile NONE, family None; test 2 ΔHC +190, Δλ = 1.090-1.020 = +0.070 >= +0.05, so profile RICH_ATTENUATING, which is not in `_GAS_FAMILY`, so family None.
(d) No contradiction blocks the work; `elev_o2` is read only by the flat-cam branch, so R1 removes the parameter and the `frame.gas_o2` argument.
(e) Teach-back: delete the rising-ΔHC branch, its two constants and the two literals so the delta engine never names worn rings or flat cam, and pin that with two renamed tests and the wiki rows. The decisive check is the comlab suite green with both renamed tests red on the base, an empty grep for the four names, and all register and facts checks OK after re-keying.

## Assumptions worked past
- P3 line 469 read as 470 (same literal, unique in the file).
- The `.blocker.json` (header-authorised) goes into commit 3 with the note and the RESULT.
- `test_delta_engine.py:164` uses `primary_profile="WORN_PISTON_RINGS"` on a hand-built `DeltaSignature` (`primary_profile: str`). R2 names only the two gas tests, so it stays.

## Signatures
- `DeltaEngine._match_gas_profile(d_hc: int | None, d_nox: int | None, d_lambda: float | None) -> GasProfileLit` (was a 4th parameter `elev_o2`). Raises nothing. Single caller: `_delta_gas`.
- Boundary cases: `d_hc` None -> falls to the Δλ check; `d_lambda` None -> `NONE`; rising ΔHC of any size -> Δλ check, then `NONE`.
- Approach: delete the branch (R1). Rejected: keeping the branch and dropping only the family mapping (leaves a profile literal that a source contradicts).

## Red gate
- On the base, `pytest tests/unit/test_delta_engine.py -k t_aud_611`: `2 failed`.
  - `test_delta_engine.py:452 AssertionError: assert 'WORN_PISTON_RINGS' == 'NONE'`
  - `test_delta_engine.py:483 AssertionError: assert 'FLAT_CAM' != 'FLAT_CAM'`
- After R1, both pass. Actual profile of the elevated-O₂ test: `RICH_ATTENUATING`, family `None`.

## Work
- Commit 1 `13603243`: R1 (constants, branch, literals, `_GAS_FAMILY` entries and the `elev_o2` parameter with its
  `frame.gas_o2` argument removed; docstring updated), R2, R3 (line count 194 before and after).
- R4 dry run: comlab-code `moved 23 changed 0 gone 2` (K0010, K0012); comlab-wiki `changed 2` (C0656, C0658).
  Applied, then comlab-code `--apply --drop-gone`: `DROPPED candidates K0010 K0012 claims CK0010 CK0012`.
- Step 4 failed with CW0438 (`≥ +100`), CW0439 (`100–150`), CW0440 (`> 300`), CW0444 (`≥ ~2.5`): value not in the line.
  The new lines hold no measured number, so per R4 each claim takes the line's own value: `not diagnosed`
  (Python `csv`, LF kept, claim id and other fields kept). After that: `CLAIMS OK comlab/wiki candidates 512 covered claims 592`.
- `facts.py build`: wrote FACTS.csv and FACT_MEMBERS.csv. Status counts (from FACTS.csv, HEAD vs tree):
  CONTRADICTED 6 -> 4, OPEN 67 -> 69; CONFIRMED 469, DESIGN_PARAMETER 760, PARTLY 777 unchanged.

## Blocked
`facts.py check` fails, and R4 does not explain it (R6, hard):
```
FAIL crosscheck_comlab.csv CK0010 claim_id: CK0010 is in no register
FAIL crosscheck_comlab.csv CK0012 claim_id: CK0012 is in no register
FAIL RULINGS.csv CK0010: anchor is in no fact
FAIL RULINGS.csv CK0012: anchor is in no fact
```
Command: `cd labs/gaslab/audit_tasks/wikiaudit && $PY -I facts/facts.py check`.
For CK0013, the T-AUD-513 precedent (`6ef21c8d`) removed the crosscheck row, removed the `RULINGS.csv` row and added a `retired.csv` row.
`RULINGS.csv` is Cowork's (R5, Out of scope), and `retired.csv` is not in `### Files to touch ###`, so I stopped.
The crosscheck rows are in scope, but they depend on the same ruling, so I left them as they are.
Record: `T-AUD-611.blocker.json` (1 soft STALE-ANCHOR, 1 hard SCOPE).
The R4 working-tree changes are left uncommitted for Cowork (the 7 files in RESULT); commit 2 is not made.

## VERIFICATION GATE
- Step 1: `1089 passed, 5 skipped in 10.06s` (no `failed`). PASS.
- Step 2: no output (grep rc 1). PASS.
- Step 3: four `CLAIMS OK` (comlab 743/793, gaslab 188/191, rest 406/447, vinlab 135/135). PASS.
- Step 4: `CLAIMS OK comlab/wiki candidates 512 covered claims 592` PASS; facts check 4 FAIL lines, rc 1. FAIL.
- Step 5: only this row's files (7 R4 files uncommitted, note and blocker untracked).
Verdict: BLOCKED (facts check).

## CODE REVIEW
- py_compile, `ruff check`, `ruff check --select S`: clean on both .py files.
- pyright: 17 errors, all on lines the diff does not touch (`delta_engine.py:320,323,479-484` Optional
  `gas_lab_output` access; `test_delta_engine.py:110-116` helper kwargs). None introduced; not fixed (out of scope).
- Anti-orphan: no new name. `grep -rn "WORN_PISTON_RINGS\|FLAT_CAM\b"` finds no reader of the removed gas literals
  outside the file. `test_delta_engine.py:164` builds a `DeltaSignature(primary_profile="WORN_PISTON_RINGS")` (a `str` field), which is still valid.
- Scope: each changed line traces to R1-R4. `_match_gas_profile` now uses one `if d_hc is not None and d_hc <= ...`
  (the same logic as the old nested form after the rings branch is removed).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, implementation, hand-back | 2026-12-12T18:04:49Z | 2026-12-12T18:10:14Z | 5.4 | ABSENT |

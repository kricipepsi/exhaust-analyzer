# T-AUD-357 progress note

Task: `apps/wired/audit_tasks/T-AUD-357_cam_timing_ct005_ltft_357(2).md`. Branch `audit-T-AUD-357`.

## First action (2026-12-10T00:18:19Z)

- `git status --porcelain`: no line. Branch: `audit-T-AUD-357`. `git rev-parse --short HEAD`: `9a5f7d32` (BASE).
- P0 lines, as expected:
  `CT-005 stft_b1 in_range (-5.0, 5.0)` / `CT-005 ltft_b1 in_range (-5.0, 5.0)`.
- Preconditions: `checked`, no `MISSING` line.

BASE: 9a5f7d32
BASE_RUN: 20261210_011857

## Baseline (on BASE)

- step 1 (comlab `registry tests`): `998 passed, 5 skipped in 9.88s` (P1 was 986 passed; earlier rows of the night added tests).
- step 2 (`apps/wired`): `200 passed in 8.39s` (= P2).
- step 3 (v7 corpus, run `20261210_011857`): fault_family 96, fault_code 175, state 10, confidence 132,
  perception_gap 75, demotion_note_contains 5.
- step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`; gaslab 188/191; rest 406/447; vinlab 122/122.
- step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 119,
  DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`.

## Readiness

- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-357`, BASE `9a5f7d32`, P0 lines exact.
- (b) The NEW test `test_t_aud_357_fix_values` must fail on the base on the ltft_b1 assert, because the base holds
  ltft_b1 in_range -5.0..5.0 (P0). The failing line is recorded below after the red run.
- (c) Independently derived decisive value: S030 says good LTFT lies within 5-8 %, so the healthy LTFT band edge is
  ±8 %: ltft_b1 in_range (-8.0, 8.0); stft_b1 stays (-5.0, 5.0) (S037 OEM, CK0268 CONFIRMED). This equals R1.
- (d) No contradiction prevents implementation. One soft finding (R6 RULINGS row for CK0325/CK0326 does not exist;
  fact F0101 is ruled on the CK0268 row) is recorded in `T-AUD-357.blocker.json` with the chosen interpretation.
- (e) Teach-back: I widen CT-005's ltft_b1 near-zero band from ±5 % to ±8 % in `cam_timing.json` (and its description
  text), keep stft_b1 at ±5 %, pin that with a NEW test that is red on the base, and re-key the register so the
  claims and facts checks print OK. The decisive checks are the red-then-green NEW test, the clean steps 1 and 2, and
  `CLAIMS OK` x4 plus `OK facts` after the re-key.

## Assumptions worked past

- R6 says "each claim on a CHANGED line (CK0325/CK0326)". The R3 description edit also changes line 120 (claim
  CK0322, value `-5 – 5`). I update CK0322 the same way (value `-8 – 8`, crosscheck code value and note), because its
  line changes and R3 names CK0322.
- RULINGS.csv has no CK0322/CK0325/CK0326 row. The fact F0101 holds all three and is ruled on the CK0268 row
  (CONFIRMED, T-AUD-345). facts.py allows one ruling per fact. I follow the T-AUD-352 precedent: I set the CK0268 row
  to `row` T-AUD-357 and a combined note (the kept STFT reason plus the R6 stale-verdict sentence). Status stays
  CONFIRMED, fix_value and dispute stay empty. See the blocker record.
- crosscheck verdict column: R6 names only the code value and the note, so the `MATCH` verdict stays as is.

## Red run (NEW test on the base rule file)

`cd labs/comlab && pytest -q registry/tests/test_cam_timing_rules.py -k t_aud_357` before the JSON edit:
`E       AssertionError: assert ('in_range', -5.0, 5.0) == ('in_range', -8.0, 8.0)` on the line
`assert trims["ltft_b1"] == ("in_range", -8.0, 8.0)` (1 failed). After the edit: 35 passed in the file.

## Work

- Commit 1 `d705c4bd`: `cam_timing.json` CT-005 ltft_b1 range_low/high -5.0/5.0 -> -8.0/8.0 and the description
  `ltft_b1 in_range [-5,5]` -> `[-8,8]` (json round trip checked byte-identical before the edit); NEW test.
- resync dry run from 9a5f7d32: `moved 0 changed 3 gone 0 claims re-keyed 5`. CHANGED K2397 :120 (description),
  K2403 :135 (range_low), K2404 :136 (range_high): each is a line I edited (`git diff -U0` hunks @@ -120 and
  @@ -135,2). No GONE line. Applied with `--apply --drop-gone`.
- Claims on the changed lines: CK0320, CK0321 (values still true: P0010-P0023, stft -5 – 5; unchanged), CK0322
  (`-5 – 5` -> `-8 – 8`), CK0325 (`-5.0` -> `-8.0`), CK0326 (`5.0` -> `8.0`). crosscheck code_value set and
  note appended `T-AUD-357: now <new> (S030: good LTFT lies within 5-8 %).` RULINGS CK0268 row (F0101) per the
  blocker record. csv round trip checked byte-identical (LF) before each edit.
- facts build: status counts unchanged (CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267); only F0101's
  note moved to `ruled T-AUD-357 (RULINGS.csv CK0268)`. retired.csv and FACT_MEMBERS.csv unchanged (no row retired).
- Commit 2 `ed718771`: register.

## VERIFICATION GATE

| step | output | expected | verdict |
|---|---|---|---|
| 1 | `999 passed, 5 skipped` (base 998 + NEW test) | passed, no failed | PASS |
| 2 | `200 passed` | passed, no failed (P2) | PASS |
| 3 | fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5 (run 20261210_012241) | the counts block | PASS (identical to base) |
| 4 | `EXT-209 cam_timing -> cam_timing PASS -> PASS`, `compared 314` | one line per moved case, compared 314 | PASS |
| 5 | four `CLAIMS OK` (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122) | four CLAIMS OK | PASS |
| 6 | `OK facts: 2087 facts ... CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267` | OK facts | PASS |
| 7 | empty after the docs commit | nothing | PASS (checked after commit 3) |
| ui (report-only) | `138 passed` | 138 passed | PASS |

EXT-209 moved only in `verdict.differential_siblings`: CT-005 sibling confidence 0.85 -> 0.9 (its ltft now falls
inside -8..8); the top verdict stays CT-007 / cam_timing, PASS. Honest delta, no refit.
Previous decisive failure absent: the NEW test no longer fails (`('in_range', -5.0, 5.0)` assert gone).

## CODE REVIEW

- Scope: `git diff 9a5f7d32 --stat` names 7 files, all in `### Files to touch ###`. The rule diff is 3 lines
  (R1 rows and the R3 description); stft_b1 untouched; no DTC row changed (R2).
- Test: reads `cam_timing.json` through `_load_ruleset()` like its neighbours; asserts ltft and stft ranges and the
  description text. No row was deleted, so there is no "gone" assert. ruff clean; `ruff --select S`: 56 S101
  (base file 52; the 4 new are pytest asserts, the file's idiom); pyright 0 errors.
- Provenance: the docstring cites S030/S037 and the claim ids.
- Observation (no action): CT-005's sibling score 0.9 in EXT-209 is above its `confidence_ceiling` 0.85; it was
  0.85 on the base. The ceiling code is out of scope; flagged for Cowork.

Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (single session) | 2026-12-10T00:18:19Z | 2026-12-10T00:23:59Z | 5 | ABSENT |

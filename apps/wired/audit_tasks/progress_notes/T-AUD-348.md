# T-AUD-348 progress note

BASE_RUN: 20261210_013319

## Baseline (First action, 2026-12-10T00:32:41Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-348`. `BASE` = `65fb2480`.
- P0: `SF-003 o2_voltage gt 0.85` (matches).
- Step 1 (comlab `registry tests`): `999 passed, 5 skipped in 9.92s` (P1 was 986; earlier rows added tests).
- Step 2 (`apps/wired`): `200 passed in 8.64s` (= P2).
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`; gaslab 188/191; rest 406/447; vinlab 122/122.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`.
- v7 base run `20261210_013319`: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75,
  demotion_note_contains 5.

## Readiness
- (a) Starting state matches: clean tree, branch `audit-T-AUD-348`, P0 line printed as the task states; all 10 precondition paths present via the First action reads.
- (b) The NEW test `test_t_aud_348_fix_values` asserts SF-003 o2_voltage `gt 0.90` and the `> 0.90 V` description; on the base it must fail with an AssertionError on the value (0.85 != 0.90). Actual failing line recorded below.
- (c) Independent expected values: gate `gt 0.90` (S021 0.9 V, OW0079); strict `gt` so 0.91 fires and 0.90 is quiet; the T-AUD-108 stuck-rich case at 0.95 V passes the gate; 0.90 V no longer does.
- (d) No contradiction: R1-R3 name one row and one description; the four pin updates are named in Files to touch.
- (e) Teach-back: raise SF-003's stuck-rich o2_voltage gate from > 0.85 V to > 0.90 V (row and description) with a NEW pin test and the named pin updates, then re-key the register. Decisive check: the NEW test fails on the base and passes after, steps 1/2 green, steps 5/6 OK.

## Red gate
- NEW `test_t_aud_348_fix_values` on the base rule file: `E       AssertionError: assert [('gt', 0.85)] == [('gt', 0.9)]`
  (`1 failed, 34 deselected`). Intended reason: the value is still 0.85.

## Work
- R1/R3 via `json` (round trip byte-identical asserted first). `json.dumps` writes `0.9`, not `0.90`.
- Pins: T-AUD-105 boundary `("SF-003", 0.91, 0.90)`; T-AUD-108 case 0.95 V; T-AUD-61 row `("gt", 0.9, "GATING")`,
  `test_stuck_rich_texts_say_090`, docstring 0.90. T-AUD-105's module docstring still tells the T-AUD-105 history
  (`> 0.85 V`); not named in Files to touch, left as history.
- Commit 1 `9cba5a1e`. Resync dry run from `65fb2480`: `moved 0 changed 2 gone 0`; K3620 line 98 (description) and
  K3627 line 126 (value), both lines I edited (`git show 65fb2480:<file> | sed -n '98p;126p'`). Applied.
- Register CSVs are LF (detected per file; `csv` round trip asserted byte-identical before writing).
- facts build: CONFIRMED 119 -> 120, PARTLY 267 -> 266 (F0346 PARTLY -> CONFIRMED, ruled T-AUD-348). Commit 2 `a6d40fb2`.
- v7 delta: none (`compared 314`); no v7 case file carries an `o2_voltage` key (`grep -rlE o2_voltage --exclude-dir=runs apps/wired/v7` is empty).

## Assumptions worked past
- SOFT (blocker JSON): R6 names CK0635 as the claim on the changed line, but CK0635 is on the description line K3620
  and CK0638 on the value line K3627. Both carried `> 0.85`; step 5 checks the value number against the line text, so
  CK0638 was updated too (claims value, crosscheck code_value and note). CK0638 has no RULINGS row and stays PARTLY.
- crosscheck `wiki_value` for OW0079 still reads `> 0.85` while the task says the wiki holds `> 0.90 V`; R6 names
  only the code value, so it is left as is (remaining risk in the RESULT).

## VERIFICATION GATE
- 1: `1000 passed, 5 skipped` (base 999 + NEW), no failed. case_library.html restored.
- 2: `200 passed` (= P2).
- 3: fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5 (= base).
- 4: no moved case; `compared 314` (BASE_RUN 20261210_013319 vs 20261210_013747).
- 5: four `CLAIMS OK` lines (comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122).
- 6: `OK facts: 2087 facts, 3803 claims; ... CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
- 7: empty after the docs commit.
- Report-only: apps/ui `138 passed`.

## CODE REVIEW
- py_compile OK; `ruff check` all passed; `ruff --select S`: S101 asserts only (65 base -> 68, the 3 asserts of the NEW test).
- pyright: 1 error, `test_t_aud_108_o2_dtc_ranking.py:30:9`, pre-existing (same error on the base copy in
  `C:/4DApp/recheck/t348/base_t108.py`); not on an edited line.
- Diff re-read: rule diff is the one value and one description; every other line traces to Files to touch.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T00:32:41Z | 2026-12-10T00:39:29Z | 6.8 (408 s, `date -d` difference) | ABSENT (no context meter in this session) |

# T-AUD-587 progress note

BASE_RUN: 20261212_112504

BASE: e1edd98f (branch `audit-T-AUD-fixes-20261211`)

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, HEAD `e1edd98f`; grep shows `971:def _score_rule(`,
  `973:` P1 line, `1083:` P0 line. Preconditions print `checked` with no `MISSING`. `git status --porcelain` shows
  one pre-existing line, ` M apps/wired/audit_tasks/DISPATCH.md` (not this row's file, left alone; see Assumptions).
- (b) NEW tests (a) and (f) must fail on the base: P3 says NF-001 scores 0.93 with `longft1` and CF-002 is `None` on
  the C2 observation. Checked by running the new file before the code edit.
- (c) Independent expectation: with `longft1` 14.0, `abs(14.0) >= 10.0` is true, so NF-001 returns `None`; with
  `longft1` 6.9 or no trim the guard is false and NF-001 keeps its base score (0.93). On `_C2`,
  idle trim 4.0 + 14.0 = 18.0 (not <= -15, so not rich) and `catalyst_index_ratio` 0.2 (not > 0.75), so the C2 state
  is `NORMAL` (integration_shim.py:1062-1076) and the CF list returns `None` for CF-001 and CF-002 (P3). With CF-002
  out of the list it falls through to `_score_rule_raw` (not `None` if its rows fire on the elevated LTFT); CF-001
  stays `None`.
- (d) No contradiction: R1, R2 and R3 name exact lines and tests; Files to touch covers every write.
- (e) Teach-back: add an NF-001 trim disqualifier before `c9_state = ...` and drop CF-002 from the C2 catalyst list in
  `_score_rule`, plus seven new tests. The decisive check is NEW (a) and (f) red on the base and green after, M1-M6 each
  red on its named test, and the v7 corpus moving exactly the three P2 cases with no PASS -> FAIL.

## Assumptions worked past

- `apps/wired/audit_tasks/DISPATCH.md` is modified before this row started and is not in the step 7 parallel list. It is
  not this row's file: I do not stage, edit or restore it. SOFT; recorded here and in the RESULT.

## Baseline (before any edit)

- Step 1: `1066 passed, 5 skipped in 9.19s`
- Step 2: `212 passed in 8.18s`
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447), vinlab (135/135)
- Step 6: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`
- Corpus base run `20261212_112504`: fault_family 62, fault_code 91, state 5, confidence 95, perception_gap 66,
  demotion_note_contains 5.

## Blocked

HARD stop under R6 ("if any pre-existing test fails"). Record: `progress_notes/T-AUD-587.blocker.json` (validator `OK`).

1. CONTRADICTION: R2 (drop CF-002 from the C2 catalyst list) fails the pre-existing test
   `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py::test_decel_co_does_not_mark_catalyst_failed[0.8-True-CF-002-0.801]`
   (`assert None == 0.801`). The test pins CF-002 at 0.801 through the C2 failed-catalyst boost at index 0.80 (line
   58). This is the exact membership R2 removes, so no correct R2 can pass it. Files to touch does not authorise an edit
   to that test. Settling command: step 1 with R1+R2 applied prints `1 failed, 1072 passed, 5 skipped`. The test file
   alone on the base prints `16 passed`. P2 was measured on the v7 corpus only.
   Proposed correction (Cowork's ruling): authorise `labs/comlab/tests/unit/test_t_aud_203_decel_co_not_cat.py` and
   drop the `("CF-002", 0.801)` row, or expect `None` for CF-002 at every index. That is the R2 semantics: a failed
   catalyst index does not support masking.

## Work done before the stop (all reproducible from `C:/4DApp/recheck/T-AUD-587/`)

- R1+R2 written as ruled: `T-AUD-587_r1r2.patch` (`git apply --check` passes on `e1edd98f`); full file `edited_shim.py`.
- R3 tests: `test_t_aud_587_nf001_trim_cf002_c2.py` (7 tests). Red on base: (a), (b), (c), (d), (f) FAILED; (e), (g)
  passed. After R1+R2: `7 passed`.
- Mutants (`mutants587.py`, each reverted in `finally`): M1 fails (a)-(d); M2 fails (b); M3 fails (c); M4 fails (d);
  M5 fails (e); M6 fails (f).
- Lint: py_compile OK; `ruff check` and `ruff check --select S` "All checks passed!"; pyright `0 errors, 0 warnings`.
- Step 2 after edits: `212 passed in 8.42s`.
- Step 3 after edits, run `20261212_112726`: fault_family 61 (62), fault_code 90 (91), state 2 (5), confidence 93
  (95), perception_gap 66 (66), demotion_note_contains 5 (5).
- Step 4: `CASE-015 NF-001 -> CF-002 0.8 FAIL -> PASS`; `EXT-232 NF-001 -> CF-002 0.8 FAIL -> FAIL`;
  `EXT-233 NF-001 -> VL-001 0.85 FAIL -> FAIL`; `compared 314`. P2 held exactly; no PASS -> FAIL.
- After the stop: shim restored with `git restore`, the new test removed from the tree (byte-identical archive
  checked with `cmp`), so the shared branch suite stays green for parallel rows. No commit.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to hand-back | 2026-12-12T10:24:25Z | 2026-12-12T10:29:08Z | 4.7 | ABSENT |

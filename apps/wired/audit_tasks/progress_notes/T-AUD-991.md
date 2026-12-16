# T-AUD-991 progress note

## Baseline

`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
-> no status line; `audit-T-AUD-fixes-20261211`; `84e30374` (BASE).
BASE is one commit after P3's `9ec3615f` (`git log --oneline 9ec3615f..HEAD` -> `84e30374 audit: author T-AUD-991`,
which touches only task files). Preconditions: no `MISSING` line, then `0`.
P1: `grep -c "_separate_o2_bias_high_by_trim(candidates" ranking.py` -> `1`; low -> `0`.
Verification on base: step 1 `no tests ran in 0.18s`; step 2 `518 passed, 1 skipped, 4 deselected in 35.70s`;
step 3 `0`; step 4 empty.

Base probe (classify vs rank_candidates, the 24 cases): every NARROWBAND case and WIDEBAND co 6.81 rank
`['O2_SENSOR_BIASED_LOW', 'RICH_MIXTURE']`; classify gives RICH_MIXTURE for None/-15 and O2_SENSOR_BIASED_LOW for
+15. WIDEBAND co 5.62/3.69/2.55: only RICH_MIXTURE is a candidate, both functions agree.

## Readiness

(a) Starting state matches the task: clean tree, named branch, BASE `84e30374`, precondition `0`, suite 518/1/4.
(b) The new test fails on BASE for the intended reason: ranked first is O2_SENSOR_BIASED_LOW where classify() gives
RICH_MIXTURE (None, -15), and RICH_MIXTURE stays in the ranked list where classify() dropped it (+15).
(c) Independent expected value: after the R1 call, rank_candidates keeps the same post-trim candidate set as classify()
Step 4, so the ranked list is [RICH_MIXTURE] for None/-15 and [O2_SENSOR_BIASED_LOW] for +15 where both were
candidates; probe output above gives the base values these differ from.
(d) No contradiction blocks the work. See the assumption below on the base failure count.
(e) Teach-back: add one `_separate_o2_bias_low_by_trim` call (and its import) in `rank_candidates` after the high-bias
call, plus a 24-case parity test. Decisive check: the parity test is 24 passed after, its NARROWBAND None/-15 cases
fail on BASE, and the gaslab suite is 542 passed, 1 skipped, 4 deselected.

## Assumptions worked past

- R2 says the mutant (no R1 call) fails "the None and -15 NARROWBAND cases". On BASE more cases fail: also WIDEBAND co
  6.81 None/-15 (ranked first is O2_SENSOR_BIASED_LOW) and the +15 cases where both signatures are candidates
  (RICH_MIXTURE is in the ranked list but classify() dropped it). I read R2 as "at least these fail"; the extra
  failures are the same defect. Not a stop.
- "A signature classify dropped by the trim rule": the test takes the pair {RICH_MIXTURE, O2_SENSOR_BIASED_LOW}; when
  both survive classify() Step 4 resolution (`_resolve_candidates` on `_matching_fault_candidates`), the one that
  classify() did not return is the dropped one. When only one is a candidate, there is nothing dropped to check.

## Red gate (BASE, before the R1 edit)

`pytest -q tests/unit/test_t_aud_991_ranking_trim_parity.py` -> `15 failed, 9 passed in 0.68s`. Failure lines:
- 10x `AssertionError: assert 'O2_SENSOR_BIASED_LOW' == 'RICH_MIXTURE'`: NARROWBAND co 6.81/5.62/3.69/2.55 with
  trim None and -15 (the 8 cases that R2 names), plus WIDEBAND co 6.81 None and -15.
- 5x `AssertionError: assert 'RICH_MIXTURE' not in ['O2_SENSOR_BIASED_LOW', 'RICH_MIXTURE']`: NARROWBAND x4 and
  WIDEBAND co 6.81 with trim +15.
For example: `FAILED ...::test_ranked_first_matches_classify[NARROWBAND-6.81-10.84-None]`,
`...[NARROWBAND-6.81-10.84--15.0]` (and so on for co 5.62, 3.69, 2.55).
The mutant (BASE without the R1 call) is this run.

## Implementation

R1: `ranking.py` imports `_separate_o2_bias_low_by_trim` beside the high one, and calls it immediately after the
`_separate_o2_bias_high_by_trim` line, with the comment the task gives. The order is the same as in `classify()`
Step 4. Commit `1ffd59b5`.

## Finding: T-AUD-673 test relied on the gap (SOFT, `T-AUD-991.blocker.json`)

The gaslab suite after R1 gives `1 failed, 541 passed, 1 skipped, 4 deselected`, not the expected 542 passed.
`tests/unit/test_t_aud_673_d12_rank_passes_dna.py::test_ranked_candidates_agree_with_classify` calls
`classify(..., fuel_trim=15.0)` but `rank_candidates(...)` with no trim (line 27), and asserts that O2_SENSOR_BIASED_LOW is ranked.
With no trim, R1 correctly drops it: `rank_candidates` gives `['RICH_MIXTURE']`, which is what `classify()` gives with no trim.
With `fuel_trim=15.0` it gives `['O2_SENSOR_BIASED_LOW']` (probe). That file is not in `### Files to touch ###`, so I did not edit it.
Likely correction: pass `fuel_trim=15.0` to `rank_candidates` at line 27.

## Other classify()/rank_candidates() differences (out of scope, not fixed)

- `classify()` computes `validity` (with `EXTERNAL_O2_SUSPECT` when `fuel_trim` is set) and passes `validity=` to
  `_definitive_match`; `rank_candidates()` does not pass `validity`. Not probed for a ranking difference.

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `1ffd59b5`:
1. `24 passed in 0.48s`: PASS (base: `no tests ran`).
2. `1 failed, 541 passed, 1 skipped, 4 deselected in 34.13s`: FAIL against expected 542 passed. Cause: the T-AUD-673
   test above, outside the write scope (soft blocker). The 24 new tests account for 518 -> 542 collected.
3. `2`: PASS (base `0`).
4. Before the last commit, only this row's files. After the last commit, empty for this row (see RESULT).
Task-end gate: py_compile OK; `ruff check` all passed; `ruff --select S` gives S101 only in the test (the twin
`test_t_aud_983_rank_trim.py` gives 10 S101, the same convention); pyright `0 errors, 0 warnings`; deployed-layout
import `IMPORT_OK`. baseline.sh and isolation.py: NOT RUN (a single gaslab-internal edit with no new cross-lab import;
the task's Verification does not name them).
Verdict: BLOCKED on step 2 only, by a soft scope finding. R1 and the test are complete.

## CODE REVIEW

- Scope: `git show --stat 1ffd59b5` -> ranking.py (+2) and the new test (+53) only. R1 adds exactly an import and one call, with the given comment. CLEAN.
- Contracts / provenance / boundaries: no new field, no new literal in production code, no cross-lab import. CLEAN.
- Anti-orphan: no new production name. The existing `_separate_o2_bias_low_by_trim` now has a second reader (ranking.py). CLEAN.
- Test: no network. The dropped-signature check is vacuous for the 9 cases where only RICH_MIXTURE is a candidate (WIDEBAND co 5.62/3.69/2.55). There, the first-signature check carries the case.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + implement + verify | 2026-12-16T09:41:56Z | 2026-12-16T09:46:20Z | 4 | ABSENT |

# T-AUD-77 progress note — G5b rich LTFT gates

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-77`, `git status --porcelain` empty,
  `rehearsal` printed; preconditions print `checked` with no `MISSING`. HEAD `b2103ec` (task-authoring commit only)
  descends from `fix/T-AUD-74` `0fc85fe`; `git diff --stat fix/T-AUD-74 HEAD` touches no registry file. Registry lines
  1175 (-15.0, ERR-RM-003), 1205 (-12.0, ERR-RM-004), 1270 (-20.0, ERR-RM-007) are where `rehearsal.patch` says.
- (b) The new test fails for the intended reason on base: the three cases whose admission flips (RM-004 @-11,
  RM-003 @-13, RM-007 @-21) fail on the old bounds; confirmed by running it after the copy, before the JSON edit
  (see `## Red gate`).
- (c) Independent derivation with `x <= bound`: old bounds -12/-15/-20 give RM-004@-11 F (want T), @-9 F ok;
  RM-003@-13 F (want T), @-9 F ok; RM-007@-21 T (want F), @-23 T ok, @-25 T ok → `3 failed, 4 passed` = P1. New bounds
  -10/-10/-23 give all 7 as expected → `7 passed` = P2.
- (d) No contradiction: R2 edits are inside `### Files to touch ###`; R3 (in-place edit) and step 4 (diff equals
  patch) agree.
- (e) Teach-back: change the three v1 `longft1` LESS_THAN_OR_EQUAL values in the registry to -10/-10/-23 in place and
  add Cowork's 7-case test, committed on `fix/T-AUD-77`. Decisive check: the new test goes 3 failed → 7 passed, the
  registry diff equals `rehearsal.patch`, and suites/corpus equal P2 (corpus `changed 0 of 314`).

## Assumptions worked past

- Criterion 3 says `git status --porcelain` is empty after the commit, but this task's own Deliverables 2-3 (this
  note and the RESULT) are untracked files inside the clone, and R2 says the commit holds only the two R2 files. Chosen
  (SOFT, reviewer can see it): the commit holds only the two R2 files; after it, `git status --porcelain` shows only
  the note and the RESULT as `??`, which Cowork commits on acceptance (as with T-AUD-74/76).

## Red gate

Test copied byte-identical (`cmp` → `same`); before the JSON edit:
`3 failed, 4 passed` — FAILED `[ERR-RM-004--11.0-True]`, `[ERR-RM-003--13.0-True]`, `[ERR-RM-007--21.0-False]` (= P1).

## Change

`sed -i` on lines 1175 / 1205 / 1270 only (file is LF, 0 CR before and after); `git diff --stat`: 1 file, 3+/3-.
Commit `b717d09` on `fix/T-AUD-77`: registry + new test, 2 files.

## VERIFICATION GATE

| step | expected (P2) | observed | verdict |
|---|---|---|---|
| 1 registry | `557 passed, 5 skipped` | `557 passed, 5 skipped in 2.28s` | PASS |
| 1 comlab | `621 passed` | `621 passed in 10.82s` | PASS |
| 2 wired | `193 passed` | `193 passed in 8.33s` | PASS |
| 2 new test | `7 passed` | `7 passed in 0.41s` (was `3 failed, 4 passed`) | PASS |
| 3 corpus | `changed 0 of 314`, `223 of 314 (before 223)`, `gained 0 lost 0` | identical, exit 0 | PASS |
| 4 patch diff | no output | no output (grep exit 1), run after the commit | PASS |

`case_library.html` restored after step 1; `py -m ruff check` on the new test: `All checks passed!`.

## CODE REVIEW

- Scope: exactly the three `value` fields of R2 changed; operators stay `LESS_THAN_OR_EQUAL`; no other fault row
  (ERR-RM-006, ERR-CF-005/006, ERR-MF-002 out of scope) touched. JSON not re-serialised (3-line diff).
- Test file is Cowork's copy, unchanged (`cmp`). It asserts the boundary on both sides of each new bound.
- No findings.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| whole session (precheck → verification → commit) | 2026-12-06T16:22:48Z | 2026-12-06T16:24:42Z | 1.9 (114 s, `date` arithmetic) | ABSENT |

Stop rule 35 min not reached.

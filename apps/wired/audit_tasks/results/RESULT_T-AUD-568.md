# Result

## Status
completed

## Summary
Under decisive C6 (`O2_LAZY_OR_BIASED` or `MAF_UNDERREAD`, with C5 and C4 not decisive), `MF-001` and `CF-001` now
return `None` unless one of their own DEFINITIVE chemistry/OBD rows or positive (`any_match`/`all_match`) DTC rows
holds. New helper `_has_own_strong_evidence` (R1) and the guard as the first statement under `if c6_decisive:` (R2).
In the v7 corpus, CASE-045 and CASE-048 move `misfire -> sensor_fault`; `fault_family` failures 85 -> 83; no other case
moved, no PASS -> FAIL. P1 held exactly.

## Files changed
- `repo/labs/comlab/registry/integration_shim.py` (R1, R2; +15 lines)
- `repo/labs/comlab/registry/tests/test_t_aud_568_c6_prunes_weak_mf_cf.py` (new, R3; 3 tests)
- `repo/apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`
  (written by `resync_register.py --apply`)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-568.md`, this RESULT
- `FACTS.csv`, `FACT_MEMBERS.csv`: `facts.py build` rewrote them with no content change (no git diff), so not committed.

## Commands executed
- First action, Preconditions, Verification steps 1, 2, 5, 6 (baseline), base corpus run -> `BASE_RUN: 20261212_011908`.
- Red run of the new tests on the base; inner loop (py_compile, ruff, ruff S, pyright).
- Commit 1; mutants M1-M3 (Edit + `git restore`); Verification steps 1-4.
- `resync_register.py --register comlab-code --base a2f01efe` (dry run, then `--apply`); `facts.py build`;
  Verification steps 5-6; commit 2; deployed-layout import; `audit/tools/isolation.py`.

## Validation evidence
- Step 1: `1063 passed, 5 skipped` (base `1060 passed, 5 skipped`); no `failed`. Step 2: `212 passed` (base 212).
- Step 3 counts, before -> after: fault_family 85 -> 83; fault_code 149 -> 149; state 7 -> 7; confidence 111 -> 111;
  perception_gap 67 -> 67; demotion_note_contains 5 -> 5.
- Step 4 (every printed line):
  - `CASE-045 misfire -> sensor_fault 0.9510000000000001 -> 0.95 FAIL -> FAIL`
  - `CASE-048 misfire -> sensor_fault 0.9510000000000001 -> 0.95 FAIL -> FAIL`
  - `compared 314`
  Both cases still FAIL their overall outcome on other dimensions; the family dimension is the one that moved.
- R5 dry run: `RESYNC comlab-code base=a2f01efe moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3 (dry run)`;
  every changed CSV row names `integration_shim.py` (`git diff -U0 ... | grep -vc integration_shim.py` -> 0).
- facts build: status counts unchanged (CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699).
- Step 5: `CLAIMS OK` for comlab, gaslab, rest, vinlab. Step 6: `OK facts: 2079 facts, 3797 claims; ...`.
- Mutants: M1 fails (a), M2 fails (b), M3 fails (c); each 1 failed, 2 passed; each reverted.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | base red run: (a) `assert 0.9510000000000001 is None` failed; after: 3 passed; M1/M2/M3 fail (a)/(b)/(c); steps 1-2 no failure |
| 2 | MET | `git diff a2f01efe --stat -- labs/comlab apps/wired/wired`: only `integration_shim.py` and the new test file |
| 3 | MET | step 4 lines and both count blocks above; P1 held (FAIL -> PASS on family for exactly CASE-045, CASE-048; PASS -> FAIL 0) |
| 4 | MET | step 5 four `CLAIMS OK`; step 6 `OK facts` |

## Decisions the task did not specify
- M3 realisation: the same guard placed just before `# Fall back to C6 sensor dynamics`, with no C6 condition.
- Mutants run by Edit on the in-scope file after commit 1 and undone with `git restore` (a helper script under
  `recheck/` was refused by `impl_guard` as outside the write scope).
- `resync_register.py` prints no per-line MOVED list; "only MOVED lines in integration_shim.py" was checked from its
  `changed 0 gone 0` summary plus the CSV diff.
- `baseline.sh` NOT RUN: not in the task's Verification; the comlab and apps/wired suites cover the touched file.

## Pre-existing changes preserved
None existed: the First action `git status --porcelain` was empty. No parallel-row files appeared.

## Rollback
`git -C C:/4DApp/repo revert HEAD 441fd563 60dbb363` (HEAD = commit 3, while nothing follows it) on `audit-T-AUD-fixes-20261211`.

## Remaining risks or uncertainties
- CF-001 under decisive C6 has no dedicated unit test (R3 names MF-001 only); it shares the guard line and helper.
- The guard is narrower than V3 (C6 block only, not under decisive C5/C4); on this corpus the move equals V3's.

## Branch and log
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline a2f01efe..HEAD
<commit 3> docs(T-AUD-568): progress note and result   (the commit that holds this file; its sha is in `git log`)
441fd563 chore(T-AUD-568): re-key comlab code register after integration_shim edit
60dbb363 fix(T-AUD-568): decisive C6 prunes MF-001/CF-001 without own DEFINITIVE or DTC row
```

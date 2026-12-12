# Result

## Status
completed

## Summary
Added `_rich_side(obs)` to `labs/comlab/registry/integration_shim.py` and guarded the C5 lean boost (P0) and the C4
`PERSIST_LEAN` boost (P1) with it. A gaslab `lambda_chem` below 0.98 now makes an LC/VL rule fall through to its raw
score. A missing `lambda_chem` never blocks the boost. The edit is exactly `C:/4DApp/recheck/T-AUD-588/variant.patch`.
Six new tests cover it, and the mutants M1-M5 are each caught. On the corpus, P3 held exactly: CASE-020, EXT-211,
EXT-212 and era2_015 moved LC-002 -> MF-001 0.901, with no other change in 314 cases.

## Files changed
- `labs/comlab/registry/integration_shim.py` (R1, +8/-2)
- `labs/comlab/registry/tests/test_t_aud_588_lean_boost_rich_side.py` (R2, new, 6 tests)
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv` (R4, as written by `resync_register.py --apply`)
- `apps/wired/audit_tasks/progress_notes/T-AUD-588.md`, `apps/wired/audit_tasks/results/RESULT_T-AUD-588.md`
- Not changed: `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv` and `FACT_MEMBERS.csv`. `facts.py build` rewrote them with identical content.

## Commands executed
- First action, Preconditions, and Verification steps 1, 2, 5 and 6 as written; the base corpus produced run `20261212_121002`.
- `git apply C:/4DApp/recheck/T-AUD-588/variant.patch`
- The new test file on the base and after the edit; M1-M5 by `sed`, each undone with `git checkout -- integration_shim.py` + `git apply variant.patch`.
- `py_compile`, `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath ...`, deployed-layout `from wired import diagnose`.
- `resync_register.py --register comlab-code --base cc9990c3` (dry run, then `--apply`); `facts/facts.py build`.
- Verification steps 1-7 after the edit.

## Validation evidence
- New tests on base: `3 failed, 3 passed` ((a), (b), (e)). After: `6 passed`.
- Mutants: M1 -> (a) and (e) fail; M2 -> (b); M3 -> (c); M4 -> (d); M5 -> (e).
- Step 1: `1079 passed, 5 skipped` (base `1073 passed, 5 skipped`); no `failed`. Step 2: `212 passed` (base the same).
- Step 3, run `20261212_121212` vs base `20261212_121002` (per-dimension failure counts, accuracy cases):

  | dimension | base | after |
  |---|---|---|
  | fault_family | 59 | 56 |
  | fault_code | 89 | 89 |
  | state | 2 | 2 |
  | confidence | 93 | 90 |
  | perception_gap | 66 | 66 |
  | demotion_note_contains | 5 | 5 |

  The base block went to `/dev/null` per the First action. The base counts were recomputed from `results.json`; the same method reproduces the printed after-run block exactly.
- Step 4 (every line printed):
  ```
  era2_015 LC-002 -> MF-001 0.901 RAN -> RAN
  CASE-020 LC-002 -> MF-001 0.901 FAIL -> FAIL
  EXT-211 LC-002 -> MF-001 0.901 FAIL -> FAIL
  EXT-212 LC-002 -> MF-001 0.901 FAIL -> FAIL
  compared 314
  ```
  **P3 held.** No PASS -> FAIL. No parallel relabel moved a case. Per dimension, CASE-020/EXT-211/EXT-212 have fault_family and confidence FAIL -> PASS; fault_code stays FAIL. era2_015 (accuracy_excluded) has fault_family PASS -> FAIL.
- Resync dry run: `RESYNC comlab-code base=cc9990c3 moved 27 changed 0 gone 0 claims re-keyed 11 crosscheck rows 3 (dry run)`. Apply: the same line without `(dry run)`. In the CSV diff, all changed rows name `integration_shim.py` (other rows: 0).
- Facts build: `OK facts: 2079 facts, 3797 claims; ... CONFIRMED 449, DESIGN_PARAMETER 756, OPEN 175, PARTLY 699`. No status count changed.
- Step 5: `CLAIMS OK` for comlab (745/795), gaslab (188/191), rest (406/447) and vinlab (135/135). Step 6: `OK facts: 2079 facts, ...` (as above).
- ruff: `All checks passed!` (both runs); pyright: `0 errors, 0 warnings, 0 informations`; import sanity: ok.
- Step 7: run after commit 3 and pasted below.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | (a) and (b) fail on the base; 6/6 pass after; M1-M5 each fail their named test; steps 1-2 print no failure |
| 2 | MET | `git diff cc9990c3 --stat -- labs/comlab apps/wired/wired`: `integration_shim.py` and `test_t_aud_588_lean_boost_rich_side.py` only |
| 3 | MET | all four step 4 lines, the before/after count table, and "P3 held" are above |
| 4 | MET | four `CLAIMS OK` lines; `OK facts: 2079 facts, ...` |

## Decisions the task did not specify
- R1 was applied with `git apply` of the measured patch, not typed by hand. The text is identical to R1, and the diff against the patch is empty apart from `index` lines.
- M5 is implemented as an early `return None` at the top of `_score_rule` for a rich-side LC/VL rule. This is the simplest form of "returns `None` in place of the fall-through".
- R4 "only MOVED lines": the tool prints only a summary line. I read `changed 0 gone 0` as no CHANGED or GONE line, and checked from the CSV diff that every moved row is in `integration_shim.py`.
- Commit 2 holds only the three codeaudit CSVs, because the facts build changed no bytes.
- Test (e) also fails on the base (base LC-001 is boosted to 1.0). The task names only (a) and (b) as base-red; (e) failing on the base is consistent with P4.
- The P5 grep prints two lines (vocabulary.py:229 lower-case `rich_mixture`, :255 `RICH_MIXTURE  # lambda < 0.98`). Line 255 is the cited edge.

## Pre-existing changes preserved
The tree was clean at the First action. No parallel-row files were present.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git revert <commit3> 5c165ed4 2fb2cd8c` (or drop the three commits from the branch before it is pushed). No push was made.

## Remaining risks or uncertainties
- CASE-020/EXT-211/EXT-212 still FAIL on fault_code: MF-001 is not the labelled code. The oracle labels and the contradicting LTFT signal packs are Cowork's data question (out of scope).
- era2_015 (accuracy_excluded) loses its fault_family PASS. It is expected by P3, but it is a visible change in a non-scored case.
- `baseline.sh` and `isolation.py` were NOT RUN: they are not in this task's Verification.

## Branch and log
```
audit-T-AUD-fixes-20261211
5c165ed4 chore(T-AUD-588): re-key comlab-code register after the rich-side guard
2fb2cd8c fix(T-AUD-588): rich-side lambda_chem blocks the C4/C5 lean override boost
```
(commit 3, step 7 and the final log are pasted below.)

## Finish line (after commit 3)
Step 7 `git status --porcelain`: empty (no line for this row, no parallel-row files).
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline cc9990c3..HEAD
0916f0f7 docs(T-AUD-588): progress note and result
5c165ed4 chore(T-AUD-588): re-key comlab-code register after the rich-side guard
2fb2cd8c fix(T-AUD-588): rich-side lambda_chem blocks the C4/C5 lean override boost
```
A fourth commit `docs(T-AUD-588): finish-line evidence` adds only this section and the final `## Time` row. It cannot record its own hash. It is on the same branch.

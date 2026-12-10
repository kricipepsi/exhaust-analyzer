# Result

## Status
completed

## Summary
`maf_per_litre` is now defined at warm idle only (freeze-frame rpm <= 1100, ECT >= 70 °C, P1); off idle or with no displacement it is None and the MAF leg abstains. LC-003 fires on `maf_per_litre < 0.30`, SF-004 on `maf_per_litre > 3.5` g/s per litre. The v7 corpus moves exactly as P2/P3 (era2_017 LC-003 -> VL-001; fault_family 84 -> 85). The comlab register was resynced; CK0447 and CK0646 are CONFIRMED and facts rebuilt.

## Files changed
- commit 1 `fc10efa8`: `labs/comlab/registry/integration_shim.py`, `labs/comlab/registry/rules/lean_condition.json`, `labs/comlab/registry/rules/sensor_fault.json`, `labs/comlab/registry/tests/test_t_aud_394_maf_warm_idle.py` (new), `labs/comlab/registry/tests/test_t_aud_393_maf_per_litre.py`, `labs/comlab/registry/tests/test_sensor_fault_rules.py`, `apps/wired/tests/test_t_coma_6_firing_predicate.py`.
- commit 2 `13d7719c`: `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_comlab.csv`, `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `FACTS.csv` (`FACT_MEMBERS.csv` was rebuilt with no change).
- commit 3: `apps/wired/audit_tasks/progress_notes/T-AUD-394.md`, this RESULT.

## Commands executed
First action, Preconditions, Verification steps 1-7 exactly as written (base and after); the base v7 run; `resync_register.py --register comlab-code --base 10919c80` (dry run, then `--apply`); `facts/facts.py build`; ruff, ruff `--select S`, pyright; import sanity; `apps/ui` pytest.

## Validation evidence
- NEW test on base: 9 failed (signature TypeError, `assert 1.5 is None`, rule rows `('maf','lt',3.5)` / `('maf','ge',3.5)`). After: passes.
- Step 1: base `1044 passed, 5 skipped` -> `1053 passed, 5 skipped`. Step 2: `209 passed` -> `209 passed`.
- Step 3 (after):
```
  fault_family             : 85 failures
  fault_code               : 149 failures
  state                    : 7 failures
  confidence               : 112 failures
  perception_gap           : 75 failures
  demotion_note_contains   : 5 failures
```
- Step 4 (BASE_RUN 20261210_171528 vs 20261210_171754):
```
era2_017 LC-003 -> VL-001
changed 82 compared 314
```
- Step 5: `CLAIMS OK group=comlab candidates 753 covered claims 807`, `group=gaslab 188/191`, `group=rest 406/447`, `group=vinlab 122/122`.
- Step 6: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 132, DESIGN_PARAMETER 508, OPEN 1132, PARTLY 315`. Changed counts vs base: CONFIRMED 130 -> 132, PARTLY 317 -> 315. Others unchanged.
- Step 7: see below (empty).
- Report-only: `apps/ui` `138 passed` (baseline 138).
- Previous decisive failure absent: the base LC-003 row `maf lt 3.5` (fixed g/s, unsourced) no longer exists; era2_017 no longer gets LC-003 from a 2500-rpm MAF reading.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | NEW file 9 failed on base, passes after; steps 1/2 `1053 passed, 5 skipped` / `209 passed` |
| 2 | MET | `git diff 10919c80 -- labs/comlab/registry/rules/`: only pid/operator/value/units of the two rows and the SF-004 description |
| 3 | MET | step 3 = P3, step 4 = P2 (pasted above) |
| 4 | MET | four `CLAIMS OK`, `OK facts`; RULINGS CK0447/CK0646 `CONFIRMED`, fix_value and dispute empty, row T-AUD-394, note + ` Code holds it (T-AUD-394).` |
| 5 | MET | `git status --porcelain` empty after commit 3, branch `audit-T-AUD-394` |

## Decisions the task did not specify
- Claim/crosscheck `quantity` stays `maf` for CK0447/CK0646 (R8 names only value, unit, condition).
- In `crosscheck_comlab.csv`, "the same code values" was applied as `code_value`, `unit` and (CK0643) `condition`; the note was appended with one space separator. CK0643's crosscheck `verdict` stays `MATCH` against TW0238 `≈ 1` because the wiki is out of scope.
- The note and RESULT are a third commit, so step 7 can print nothing.
- Context says era2_017's freeze frame is at 2800 rpm; the case CSV shows `obd_engine_rpm` 2500. Both are > 1100, so there is no effect.

## Pre-existing changes preserved
None existed (`git status --porcelain` was empty at the First action).

## Rollback
`git -C C:/4DApp/repo reset` is not needed: drop the branch's three commits over `10919c80` (for example `git revert` on the task branch). `main` was not touched.

## Remaining risks or uncertainties
- CK0643 now reads `0.30 – 3.5` while its wiki claim TW0238 and the dtclab wiki still say ≈ 1 g/s/L; Cowork's separate docs row owns that.
- Step 4 `changed 82`: all 82 differ in `verdict.differential_siblings` (the MAF rows no longer fire as siblings), 4 also in `abstained`/`abstain_reason`, and only era2_017 in fault family/code. The count matches Cowork's rehearsal.
- No OEM window below 1.5 L (ruling note): a small engine could read above 3.5 g/s/L at healthy idle.

## git
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-394
$ git -C C:/4DApp/repo log --oneline 10919c80..HEAD
4b721466 docs(T-AUD-394): progress note and RESULT
13d7719c chore(T-AUD-394): resync comlab register; CK0447/CK0646 CONFIRMED; rebuild facts
fc10efa8 fix(T-AUD-394): gate maf_per_litre to warm idle; LC-003/SF-004 use the OEM window (< 0.30, > 3.5 g/s/L)
$ git status --porcelain   (step 7, before this paste was amended into commit 3)
(empty)
```
Commit 3 was amended once to add this block; its final sha is in `git log` on the branch.

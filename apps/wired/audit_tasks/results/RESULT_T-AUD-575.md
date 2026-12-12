# Result

## Status
completed

## Summary
I implemented approach A with E = 12.0, as the approved plan and corrections C1-C7 state. The EXHAUST_AIR_LEAK CO
floor of 0.1 % stays, but it is waived when CO + CO2 < 12.0 (strict). The waiver acts in three places: the bound match
(`_matching_fault_candidates`), `_is_low_triangle_exhaust_air_leak` and `_is_external_o2_suspect_leak`.
- D40 (40 % air) now reads EXHAUST_AIR_LEAK / EXTERNAL_O2_SUSPECT.
- L115 stays LEAN_MIXTURE, D60 stays SAMPLE_INVALID / INVALID, and sample (d) stays EXHAUST_AIR_LEAK.
- v7 shows exactly the five P6 fault-code changes, `compared 314`, and no PASS -> FAIL.

## Files changed
- `labs/gaslab/gaslab/rule_engine.py`: new `_leak_co_floor_waived`; both P1 lines; the bound-match waiver.
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: new key `faults.EXHAUST_AIR_LEAK.co_floor_waiver_co_co2_max: 12.0`
  (cites GAS_WIKI §7.7 and P5). The P0 line is unchanged.
- `labs/gaslab/tests/unit/test_t_aud_575_leak_dilution_co.py`: new, tests (a)-(i).
- `labs/gaslab/wiki/05_fault_atlas_part_a.md` lines 69 and 70, `labs/gaslab/wiki/03_five_gases_reference.md` line 110.
- `apps/wired/audit_tasks/codeaudit/{candidates,claims,crosscheck}_gaslab.csv` (resync `gaslab-code`).
- `labs/gaslab/audit_tasks/wikiaudit/{candidates,claims}.csv` (resync `wiki`).
- `apps/wired/audit_tasks/progress_notes/T-AUD-575.md` and this file.
- FACTS.csv and FACT_MEMBERS.csv were rebuilt byte-identical, so they have no diff.

## Commands executed
- First action, Preconditions, and Verification 1, 2, 5, 6 as the baseline. Base v7 run: `20261212_143553`.
- Red gate: `pytest -p no:cacheprovider -q tests/unit/test_t_aud_575_leak_dilution_co.py` on base code gave
  `4 failed, 5 passed` ((a), (e), (f), (g) failed).
- Mutants M1-M6: an in-memory rewrite of the function source, then pytest over the new file and test_rule_engine.py.
  The tree was not edited for them.
- `resync_register.py --register gaslab-code --base 5fceba99` (dry run, then `--apply`), and the same for
  `--register wiki`. Then `facts.py build`.
- Verification steps 1-7. Task-end gate: py_compile, `py -m ruff check` (+ `--select S`), pyright, the import sanity
  check, and `audit/tools/isolation.py`.

## Validation evidence
1. `307 passed, 3 skipped, 4 deselected` (base `298 passed, 3 skipped, 4 deselected`; the same command both times, C5).
2. `212 passed` (base `212 passed`).
3. Run `20261212_150108`: fault_family 55, fault_code 83, state 2, confidence 87, perception_gap 66,
   demotion_note_contains 5. The base run had 57 / 85 / 2 / 87 / 66 / 5.
4. Five lines, then `compared 314`:
   ```
   era1_016 LC-001 -> EL-001 FAIL -> FAIL
   era3_019 LC-001 -> EL-001 FAIL -> FAIL
   CASE-041 LC-001 -> EL-001 FAIL -> FAIL
   YAML-PDF_HI_007 LC-001 -> EL-001 FAIL -> FAIL
   YAML-TC11 LC-001 -> EL-001 FAIL -> FAIL
   compared 314
   ```
5. `CLAIMS OK` for comlab, gaslab, rest and vinlab.
6. `OK facts: 2079 facts, 3797 claims; ...`.
7. Before commit 4, only the progress note was modified. No parallel-row files were present.

The previous decisive failure is gone: on base, D40 read LEAN_MIXTURE / EXTERNAL_O2_SUSPECT and test (a) failed. Now
test (a) passes.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | (a) fails on base (red run, 4 failed). (a)-(i) give `9 passed` after. Each mutant fails its test (table in the note: M1 (a)(g), M2 (e), M3 (f), M4 (b)(h) + test_lean_mixture_vacuum_leak_normalises, M5 (g), M6 (h)). Steps 1-2 show no failure. |
| 2 | MET | `git diff 5fceba99 --stat -- labs/gaslab/gaslab labs/gaslab/tests` lists gas_lab_ontology.yaml, rule_engine.py and test_t_aud_575_leak_dilution_co.py only. |
| 3 | MET | The five step 4 lines are listed above. They equal P6 and the plan's measured expectation: era1_016 and era3_019 move to the EL-001 code, and their fault_family and fault_code dimensions go FAIL -> PASS (the step 3 counts drop by 2 each). Their outcome stays FAIL on confidence and perception_gap. The three accuracy_excluded cases go LC-001 -> EL-001. |
| 4 | MET | Four `CLAIMS OK` lines and `OK facts`. |

## Decisions the task did not specify
- **The form of the P1 line.** The plan's two-line form made the code register key K0142/K0146 to a comment line, and
  `check_code_claims --group gaslab` failed (GK0133/GK0137: 0.1 and 0.5 not in the line text). I restored the
  register with git and rewrote each P1 line as one chained comparison
  `(0.0 if waived else min) <= co <= max`. This is extra commit 5804b4f6, with the same behaviour; the mutants were
  re-run on it.
- **The `wiki` register re-key.** R5 names only `gaslab-code`. The 2 inserted ontology lines moved 258 candidates in
  `wikiaudit/candidates.csv`, and wiki 05:69/70 changed. `check_claims.py --scope wiki` printed 260 drift errors.
  Files-to-touch authorises this re-key. The dry run showed CHANGED only C0386/C0387 and gone 0. After `--apply`,
  scope wiki prints `CLAIMS OK`.
- **The new tests' helpers.** The test file has its own `_dna`/`_classify` helpers with the same DNA as
  `test_rule_engine._dna()`. I did not import across test modules.
- **BASE.** BASE stays `5fceba99` after the redispatch. HEAD had moved to 9ac8a18b through Cowork commits that touch
  only `apps/wired/audit_tasks/`.

## Pre-existing changes preserved
None in the tree at start. `check_claims.py --scope all` reports `uncovered C0978/C0979 docs/GAS_VOCABULARY.md:242/243`.
This is pre-existing: no register row in this diff touches GAS_VOCABULARY, and that file is unchanged since BASE. It
is not one of this task's gates.

## Rollback
`git -C C:/4DApp/repo revert` the T-AUD-575 commits on `audit-T-AUD-fixes-20261211` (49de632c, 522f851e, 5804b4f6,
71398133 and the note/result commit). Nothing was pushed.

## Remaining risks or uncertainties
- The margin from L115 to E is 0.05 vol % (12.05 vs 12.0). The corpus leak cases sit 0.48 below E. A slightly more
  diluted lean idle than L115 would now read EXHAUST_AIR_LEAK beside LEAN_MIXTURE.
- A very lean undiluted engine (above λ about 1.2) with CO < 0.1 now also matches EXHAUST_AIR_LEAK. The §4.4 STFT and
  probe-occlusion split is the stated separator.
- The false-fail edge: dilution below about 18.6 % air on a stoichiometric sample keeps CO + CO2 >= 12 and is not
  waived (C3).
- The two P1 lines are long (about 190 characters). No line-length rule applies.

## Branch and log
```
$ git -C C:/4DApp/repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C C:/4DApp/repo log --oneline 5fceba99..HEAD   (before commit 4)
71398133 audit(T-AUD-575): re-key gaslab code and wiki registers (2 CHANGED P1 lines, 2 CHANGED wiki lines, 0 gone); facts rebuilt unchanged
5804b4f6 fix(T-AUD-575): keep the leak CO bounds and citation on one line for the code register
522f851e docs(T-AUD-575): wiki states that air dilution lowers CO (leak CO floor waiver)
49de632c fix(T-AUD-575): waive the EXHAUST_AIR_LEAK CO floor when CO + CO2 < 12.0 (air dilution)
9ac8a18b T-AUD-575: plan approved with corrections C1-C7
187612ef T-AUD-600 registered (answer-12 paper chain)
```
9ac8a18b and 187612ef are Cowork's commits. Commit 4 (the note and this file) follows 71398133.

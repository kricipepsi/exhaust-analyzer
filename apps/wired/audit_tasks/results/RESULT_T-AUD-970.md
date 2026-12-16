# Result

## Status
completed

## Summary
The three cam-timing idle signatures in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` now carry the eight R1
bounds. Each changed line cites `wiki: GASWIKI-06B §FAULT_<fault> (severe idle vector, T-AUD-967; RULING_963)`. The
new `test_t_aud_970_cam_bands.py` holds three parametrised cases, one ruling-table idle sample per fault, checked
against `_matching_fault_candidates`. The cases fail on BASE and on the R1-revert mutant (3 failed) and pass after the
change (3 passed). Two existing tests named by R3 were re-pinned in a separate commit, and no assertion changed. Three
soft findings are recorded in `progress_notes/T-AUD-970.blocker.json` (validator `OK`).

Branch: `audit-T-AUD-fixes-20261211`. BASE `efe380cb`.
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline efe380cb..HEAD
14a1f1c4 docs(T-AUD-970): progress note, blocker record and RESULT
02e06e2c test(T-AUD-970): re-pin test_cam_timing_advanced_nox_rises and test_cam_timing_retarded_map_partially_normalises idle samples to the new cam bands
382fb41d fix(T-AUD-970): cam-timing idle signatures carry GASWIKI-06B mass-balance bands
(+ this RESULT-log commit on top)
```

## Files changed
- `repo/labs/gaslab/gaslab/data/gas_lab_ontology.yaml`: 8 bound lines (R1), commit 382fb41d
- `repo/labs/gaslab/tests/unit/test_t_aud_970_cam_bands.py`: created (R2), commit 382fb41d
- `repo/labs/gaslab/tests/unit/test_rule_engine.py`: 2 sample lines (R3), commit 02e06e2c:
  - `::test_cam_timing_advanced_nox_rises`: idle CO2 12.0 → 14.0 (λ_chem 1.0642, inside the new ADVANCED box)
  - `::test_cam_timing_retarded_map_partially_normalises`: idle CO2 11.0 → 10.3 (λ_chem 0.8526, outside the new MAP
    box; see Decisions)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-970.md`, `T-AUD-970.blocker.json`, and this file: last commit

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current`, `git rev-parse --short HEAD` (efe380cb)
- Preconditions loop: no MISSING; `grep -c T-AUD-967` = 3
- Verification steps 1-4 on BASE and after the change (output in the note)
- Mutant: `git show efe380cb:<ontology> > <ontology>`, then step 1 → `3 failed`, then `git restore <ontology>`
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath …` on the new test file
- `audit/tools/isolation.py` (`violations: 0`); deployed import `from wired import diagnose` (ok)
- The blocker validator (`OK`)

## Validation evidence
- Step 1: base `no tests ran` (file absent) and red-gate `3 failed`; after: `3 passed in 0.40s`.
- Step 2: base `376 passed, 1 skipped, 4 deselected`; after: `379 passed, 1 skipped, 4 deselected`, with no failed or
  error lines. Before the re-pins: `2 failed, 377 passed`. The 2 failures were the two R3-named tests and no other test.
- Step 3: the eight R1 values are on lines 442, 445, 452, 454, 455, 457, 466 and 467.
- Step 4: empty after the final commit.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Verification steps 1-4 print the after-states (note § VERIFICATION GATE) |
| 2 | MET | Red gate: the 3 cases fail with `assert '<fault>' in [...]`, and the old CO2/HC bounds exclude each sample (note § Red gate). Mutant: 3 failed |
| 3 | MET | `git show --stat 382fb41d 02e06e2c`: the ontology, the new test and test_rule_engine.py (R3 only). The last commit holds only the note, the blocker record and the RESULT |

## Decisions the task did not specify
- Comment anchor: `§<FAULT>` is filled with the wiki section id `FAULT_CAM_TIMING_*` (soft finding 2). The
  `vocab: GAS_VOCABULARY §…` suffix of each line is kept.
- O2 values: I applied R1's MAF 2.0–5.0 and ADVANCED 1.00–2.50, which differ from the wiki's 2.0–6.0 and 0.6–2.5
  (soft finding 1).
- MAP re-pin direction: R3 says to move a sample "inside the new bound". The MAP test's failing assertion
  (`!= MAP` without `reading_high`) needs a sample outside the signature box, as it was on BASE. I moved the sample
  just below the new CO2 floor (soft finding 3).
- "ranks the fault in its signature window" is read as: the fault is in the `_matching_fault_candidates` output.
- The task does not name the commit for the blocker record. It goes in the last commit with the note.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at First action.

## Rollback
`git -C repo revert 14a1f1c4 02e06e2c 382fb41d (and the RESULT-log commit)` on the task branch, or `git restore --source efe380cb <path>` for any
single path.

## Remaining risks or uncertainties
- Hard-coded copies of the old idle bands remain in `gaslab/resolution.py:352-353,392` and `gaslab/rule_engine.py:461`
  (MAP λ 0.75–0.88; MAF O2 2.0–4.5, λ 1.08–1.18). With `reading_high` given, a sample in the new-but-not-old part of a
  box can match the signature and then be dropped by the 2500-RPM differentiator. This is out of scope (rule logic);
  Cowork rules on it.
- The wiki summary table (`06b…md:146-148, 161`) still shows the old MAP λ and the old MAF HC/O2 bands. The wiki is
  out of scope.
- `baseline.sh` NOT RUN: Verification scopes the gate to the gaslab suite.

# Result

## Status
completed

## Summary
I appended pairs P053-P079 (27 rows, input order) to `codeaudit/mismatch_triage.csv`, below the 52 accepted rows of
T-AUD-53. Each row has one R3 class, decided from what the code does with the value (rule tier and gate semantics,
the GASLab state gates, and the KG headline text) and from what a real reading does. Slice counts: IMPACT 8, ROUND 7,
TIER 7, NOT_SAME 5. The IMPACT pairs are P054 (trim rail text), P055/P056 (cranking CO2 text against the GASLab
INCOMPLETE_COMBUSTION band), P062/P063 (NF-001/NF-002 NOx GATING ≤ 50 ppm), P064/P065 (rich lambda) and P079
(dead-cat HC > 250 text).

## Files changed
- `repo/apps/wired/audit_tasks/codeaudit/mismatch_triage.csv` (27 rows appended; header and P001-P052 unchanged)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-54.md` (created)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-54.md` (this file)

## Commands executed
- First action and the precondition loop (as in the task): `fix/T-AUD-54`, empty porcelain, `27`, `53`, `checked`.
- Red gate before the edit: step 1 → `ERROR pair ids differ from input range P001..P079 (order included)`, exit 1.
- Reads: every `locations` line in the slice (`sed -n` around each line), the rule definitions (a venv one-liner over
  `registry/rules/*.json`), the registry `ui_diagnostic_string` and `cross_domain_matrix` of the faults in the slice,
  the `integration_shim.py` tier semantics, the GASLab `rule_engine.py` masking rule and `gas_lab_ontology.yaml`
  signatures, the wiki lines in `wiki_source`, `wiki_claims_closing.csv` for the slice claims, and the
  TYPICAL_RANGE/ANALYSER_SPEC claims in the gaslab, comlab and obdlab registers.
- Append: five `C:/4DApp/.venv/Scripts/python -` runs. Each used `csv.DictReader` on the input and
  `csv.DictWriter(..., lineterminator="\n")` in append mode, and each asserted the input order and that no row was
  duplicated.
- The `### Verification ###` steps 1-3, exactly as written.

## Validation evidence
```
# 1.
TRIAGE OK mismatch_triage.csv rows 79
{'IMPACT': 44, 'NOT_SAME': 12, 'ROUND': 12, 'TIER': 11}
exit=0
# 2.
0
27
# 3.
(no output; grep exit 1, run both before and after the commit)
```
The expected success condition holds (P4 first line, exit 0; `0` then `27`; step 3 empty). The previous decisive
failure (`pair ids differ from input range`) is absent. `file` → `CSV Unicode text, UTF-8 text`; `grep -c $'\r'` → `0`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | step 1 prints `TRIAGE OK mismatch_triage.csv rows 79`, exit 0, then `{'IMPACT': 44, 'NOT_SAME': 12, 'ROUND': 12, 'TIER': 11}` |
| 2 | MET | step 2 prints `0` then `27` |
| 3 | MET | step 3 prints nothing (grep exit 1) |
| 4 | MET | note `## Triage table (27 pairs)`, the count per class, and `## IMPACT pairs (gap_reading, one line each)` (8 lines) |

## Decisions the task did not specify
- KG `mechanical_failure_mode` and registry `ui_diagnostic_string` texts count as deciding what the technician
  concludes, because the router shows `mechanical_failure_mode` as the headline (`fault_atlas_router.py:2313`).
  This follows T-AUD-53.
- Where the analyser noise floor of a wiki ANALYSER_SPEC (CW0456 HC ±15 ppm, CW0458 O2 ±0.20 %) covers the gap, I
  ruled ROUND even on a GATING row (P057-P061). For P059 no wiki claim exists, so the source is `none` with an
  OIML R99 class 0 reason.
- SUGGESTIVE score rows set off the signature are TIER (P071, P073, P074, P076, P077), as in the operator example
  and in accepted P010/P028/P023.
- Three input `code_condition` labels name the wrong KG node (P053, P065, P075). I copied the input byte for byte
  and name the real node in `rationale`. I judged this SOFT and wrote no blocker file, because the triage does not
  depend on the label.
- I made two commits, the sheet with the note and then this RESULT, as T-AUD-53 did.

## Pre-existing changes preserved
None existed: `git status --porcelain` was empty at the first action.

## Rollback
Revert the task commits on `fix/T-AUD-54` with `git -C C:/4DApp/repo revert <sha>`, or restore the sheet with `git restore --source 0bf237f -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv`.

## Remaining risks or uncertainties
- The weakest rulings are P057-P061 (ROUND vs IMPACT), P071/P076/P077 (TIER vs IMPACT), P072/P078 (NOT_SAME) and P064
  (fix_side WIKI). The note lists the reason for each.
- An out-of-scope observation, recorded in the note: ERR-NS-003 routes on LEAN_MIXTURE and ERR-NS-001 on
  IGNITION_MISFIRE, but the GASLab CRANKING bucket does not emit those states (wiki §4.14). Those routes may be
  unreachable at cranking.
- The P059 tolerance (±0.5 % vol CO2) comes from engineering knowledge and was not checked at a source.

## Branch and log
```
$ git -C repo branch --show-current
fix/T-AUD-54
$ git -C repo log --oneline 0bf237f..HEAD   (before the RESULT commit)
a1e5d17 docs(T-AUD-54): triage code-wiki mismatch pairs P053-P079
```
The RESULT commit follows on the same branch. No push.

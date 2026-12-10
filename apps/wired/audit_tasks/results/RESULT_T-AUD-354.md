# Result

## Status
completed

## Summary
`labs/comlab/registry/rules/exhaust_leak.json` now holds the R1 values: EL-001 `longft1 ge 10.0` (CK0401, S030 problem
onset +10 %; 8 % is the normal edge) and no EL-003 `hc` row (CK0406, S032: an air leak dilutes the sample, so HC falls).
The EL-003 description now says that ambient air dilutes the sample, so HC, CO and CO2 fall and O2 rises (R3).
`test_t_aud_354_fix_values` pins both values. It fails on the base and passes after the edit. The register is re-keyed:
CK0401 is CONFIRMED, CK0406 is retired, and the facts are rebuilt. On the v7 corpus, no failure count, fault family or
outcome changed. 21 cases lose EL-001 or EL-003 from their differential sibling list.

Branch and log:
```
$ git -C repo branch --show-current
audit-T-AUD-354
$ git -C repo log --oneline 8b0113d6..HEAD
5a27f135 chore(T-AUD-354): re-key register from 8b0113d6 (8 moved, 2 changed, 1 gone); CK0401 >= 10.0 CONFIRMED; CK0406 (hc row) retired; facts rebuilt (CONFIRMED 117 -> 118, CONTRADICTED 2 -> 1, PARTLY 268 -> 267)
ef16f1dd fix(T-AUD-354): EL-001 longft1 edge 8.0 -> 10.0 (S030 problem onset, CK0401); EL-003 hc row deleted and description fixed (S032, CK0406); NEW test_t_aud_354_fix_values
```
(plus the docs commit that holds this file and the note.)

## Files changed
- `labs/comlab/registry/rules/exhaust_leak.json`: R1 (2 rows), R3 (EL-003 description).
- `labs/comlab/registry/tests/test_exhaust_leak_rules.py`: `test_probe_tip_hc_o2_evidence` now asserts that EL-003 has no hc
  row and keeps its o2 `ge` row. NEW `test_t_aud_354_fix_values`.
- `apps/wired/audit_tasks/codeaudit/candidates_comlab.csv`, `claims_comlab.csv`, `crosscheck_comlab.csv`.
- `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, `retired.csv`, `FACTS.csv`, `FACT_MEMBERS.csv`.
- `apps/wired/audit_tasks/progress_notes/T-AUD-354.md`, this file.

## Commands executed
First action, Preconditions, Verification steps 1-7 as written (baseline runs for steps 1, 2, 5, 6 and the v7 suite),
`registry/tests/test_exhaust_leak_rules.py` on the base rule file (red), `resync_register.py --register comlab-code --base
8b0113d6` (dry run, then `--apply --drop-gone`), `facts/facts.py build`, `py_compile`/`ruff`/`ruff --select S`/`pyright` on
the test file, apps/ui tests (report-only), and a field diff of the two v7 `results.json` files.

## Validation evidence
| step | base | after |
|---|---|---|
| 1 comlab | `997 passed, 5 skipped` | `998 passed, 5 skipped`, no failed |
| 2 apps/wired | `200 passed` | `200 passed`, no failed |
| 3 v7 counts | fault_family 96, fault_code 175, state 10, confidence 132, perception_gap 75, demotion_note_contains 5 | the same six counts |
| 4 delta | — | 21 cases, then `compared 314` (`20261210_010739` vs `20261210_011150`) |
| 5 claims | four `CLAIMS OK` (comlab 754/808) | four `CLAIMS OK` (comlab 753/807; gaslab 188/191, rest 406/447, vinlab 122/122) |
| 6 facts | `OK facts: 2088 facts ... CONFIRMED 117, CONTRADICTED 2, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 268` | `OK facts: 2087 facts, 3803 claims ... CONFIRMED 118, CONTRADICTED 1, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267` |
| 7 status | — | empty after the docs commit |
| apps/ui (report-only) | 138 passed | `138 passed` |

Red before the rule edit: `2 failed, 20 passed`. The failures were the NEW test (`('ge', 8.0) == ('ge', 10.0)`) and the
repinned pin (`'hc' not in ['hc', 'o2']`). The previous decisive failure is gone: the same file now gives 22 passed in the
998.

Step 4 cases. Fault family and outcome are unchanged in each. The only changed field is `verdict.differential_siblings`:
- EL-001 (0.901) drops out: era1_020, era2_003, era2_020, CASE-024, CASE-030, EXT-207.
- EL-003 (0.70-0.80) drops out: era1_001, CASE-035, CASE-037, EXP-N017, EXP-N023, EXP-N026, EXT-222, EXT-223, MECH-002,
  MECH-004, PDF-4G-02, PDF-HI-002, YAML-PDF_4G_02, case_002, case_017.

Facts status counts that changed: CONFIRMED 117 -> 118 (F0177, CK0401), CONTRADICTED 2 -> 1 (F0182, the CK0406 fact, is
gone), PARTLY 268 -> 267 (F0177). Facts 2088 -> 2087, claims 3804 -> 3803.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | the NEW test is red on the base (`2 failed, 20 passed` with the pin) and green after; step 1 `998 passed, 5 skipped`, step 2 `200 passed` |
| 2 | MET | `git diff 8b0113d6 -- labs/comlab/registry/rules/exhaust_leak.json`: 3 hunks (longft1 value, EL-003 description, hc row) |
| 3 | MET | the 21 cases and the counts, before and after, are listed above |
| 4 | MET | step 5: four `CLAIMS OK`; step 6: `OK facts`; CK0401 updated (claims, crosscheck, RULINGS CONFIRMED), CK0406 retired (crosscheck and RULINGS rows removed, `retired.csv` line) |
| 5 | MET | step 7 is empty after the docs commit; all commits are on `audit-T-AUD-354` |

## Decisions the task did not specify
- R3: I also dropped "by HC elevation" from the EL-003 differentiator clause. The deleted hc row was the only support for
  that clause. The clause now reads "Differentiated from EL-001 by the absence of mandatory LTFT or DTC evidence".
- `retired.csv`: I appended the task's literal line in append mode. A `csv` module rewrite would remove the hand-made
  quotes on 6 existing lines. The other three CSVs went through `csv` after a byte-for-byte round-trip check. All four
  files are LF. (The task says to keep each file's line ending; they are LF, not CRLF.)
- The crosscheck `line` column for the moved CK0407-CK0409 is not updated. R6 does not ask for this, and 230 crosscheck
  rows already differ from their claims line.
- Commit 3 (docs) holds the note and this RESULT, so that step 7 prints nothing. This is the pattern of T-AUD-353 (`791b07d3`).

## Pre-existing changes preserved
The tree was clean at the start. No pre-existing change.

## Rollback
On `audit-T-AUD-354`: `git revert` the docs, register and rule commits, or reset the branch to `8b0113d6`. `main` is not
touched.

## Remaining risks or uncertainties
- The fact ids after F0182 shift down by one because `facts.py build` renumbers them. A reference to F0183+ made outside
  these files by fact id (not by claim) now points one id off. This is the same behaviour as in T-AUD-340.
- EL-003 now has only one obd row (o2 `ge 3.0`) and its chemistry state. Its o2 edge is not in this row's scope.

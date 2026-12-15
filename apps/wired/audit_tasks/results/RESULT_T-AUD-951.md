# Result

T-AUD-951 — viability S14 (27 candidate cases, VOL3-3.1 .. GAS-ESO-001). Progress note:
`repo/apps/wired/audit_tasks/progress_notes/T-AUD-951.md`.

## Status
completed

## Summary

All 27 S14 cases have a verdict: **7 VIABLE, 0 FIX, 20 DROP.**

- VIABLE (rows in `S14.csv`): GAS-NORM-001, GAS-RICH-001, GAS-WVS-001, GAS-FC-001, GAS-VAC-001, GAS-LMIS-001,
  GAS-COV-001. They are gas-only rows (idle + 2500 rpm) from the `Vol7.md` matrix. Every value lies inside the wiki
  atlas band of the document's fault. All five gas checks pass on every row.
- DROP, with the main reason for each:
  - 4 Vol3 cases: the document has no numbers, and OBD or scan-tool evidence decides the case.
  - 10 `wiki-dispute` cases.
  - 3 calculation failures (GAS-LEAN-001 λ out of range; GAS-POA-001 and GAS-IMIS-001 λ mismatch). GAS-IMIS-001 is
    also tagged `wiki-dispute`.
  - 4 cases where the document and rulings do not decide the expected answer: GAS-IOX-001, GAS-VVT-001,
    GAS-CNL-001, GAS-ESC-001.

## Files changed
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S14.md` (created; commit 1)
- `repo/apps/wired/audit_tasks/testcsv_v7/slices/S14.csv` (created; header + 7 rows; commit 1)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-951.md` (created; commit 2)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-951.md` (this file; commit 2)

Scratch (outside the clone, not committed): `C:/4DApp/recheck/T-AUD-951/{draft.py,draft.csv,build.py,S14_pre.csv}`.

## Commands executed
- First action: `cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`
  → clean; `audit-T-AUD-fixes-20261211`; `7f028482` (BASE).
- Preconditions loop → `checked`.
- `C:/4DApp/.venv/Scripts/python -I C:/4DApp/recheck/T-AUD-951/draft.py C:/4DApp/recheck/T-AUD-951/draft.csv` then
  `check_case.py` on the draft (all 25 Vol7 matrix rows; 23 are S14).
- `gen_case_table.py` on `S14.csv` (the `rulings` triggers).
- The 4 `### Verification ###` steps (below).
- Read-only greps/`sed -n` of `Vol3.md`, `Vol7.md`, the GASLab wiki 04/05/06a/06b/10, `gas_lab_ontology.yaml`,
  `ranking.py`, the ledgers (T-AUD-804/833/835/934 rows).

## Validation evidence
```
# 1.
candidate slice: check_case runs on S14.csv in step 3
# 2.
verdicts 27/27 missing 0 dup 0 extra 0
csv bad 0
# 3.
7
exit 0
# 4.  (after commit 1, before commit 2)
?? apps/wired/audit_tasks/progress_notes/T-AUD-951.md
```
Base of step 2 was `S14.md missing` (file absent at Preconditions); after, it prints 27/27 and `csv bad 0`: the
previous decisive failure is gone. Step 4 after commit 2 is pasted under `## Branch and log`.

## Criteria
| # | criterion | verdict | evidence |
|---|---|---|---|
| 1 | Every Verification step prints the after-state it names | MET | steps 1-3 above; step 4 empty after the last commit (chat hand-off) |
| 2 | This row's commits touch only `### Files to touch ###` paths | MET | `git show --stat` of both commits, below |

## Verdict counts
| verdict | count | cases |
|---|---|---|
| VIABLE | 7 | GAS-NORM-001, GAS-RICH-001, GAS-WVS-001, GAS-FC-001, GAS-VAC-001, GAS-LMIS-001, GAS-COV-001 |
| FIX | 0 | - |
| DROP | 20 | VOL3-3.1, VOL3-3.2, VOL3-3.3, VOL3-4.1, GAS-LEAN-001, GAS-IMIS-001, GAS-RMIS-001, GAS-EAL-001, GAS-WPR-001, GAS-TR-001, GAS-O2H-001, GAS-POA-001, GAS-EVAP-001, GAS-IOX-001, GAS-VVT-001, GAS-O2L-001, GAS-WVT-001, GAS-CNL-001, GAS-ESC-001, GAS-ESO-001 |

## Findings

`wiki-dispute` (SPEC (g) R-WIKI; Cowork opens a research row). Each one is a primary-cited Vol7 case that contradicts
the GASLab wiki. Details and lines are in `S14.md`.
1. GAS-IMIS-001: CO 0.90 / CO₂ 10.8 against IGNITION_MISFIRE (05:54).
2. GAS-RMIS-001: a "rich misfire" with λ 1.10 / 1.08, against λ < 1.0, CO > 1.0 (05:64).
3. GAS-EAL-001: a rich exhaust air leak (λ 0.906, CO 5.63), against λ falsely > 1.05 (05:69).
4. GAS-WPR-001: 2500 HC 180 / CO 0.30 / λ 1.005, against HC > 300, CO 0.5-1.0, λ < 0.99 (06a:76).
5. GAS-TR-001: idle HC 5, against TIMING_RETARDED idle HC 300-800 (05:99).
6. GAS-O2H-001: a high-biased O2 that over-enriches, against ECU leans out (05:109-111).
7. GAS-EVAP-001: idle-clean, rich at 2500, against the pattern marked CONTRADICTED by T-AUD-546 (06b:88).
8. GAS-O2L-001: a low-biased O2 that cuts fuel, against ECU enriches (05:103-105).
9. GAS-WVT-001: HC 1500, CO 2.0, O₂ 6.0, outside both cam-retard bands (06b:41, 06b:47).
10. GAS-ESO-001: idle CO 0.80, against EGR_STUCK_OPEN CO 0-0.5 (ont, T-AUD-534).

Wiki or code values that look wrong (named, not fixed):
- **TIMING_RETARDED idle HC:** wiki `05_fault_atlas_part_a.md:99` says HC 300-800 ppm. `gas_lab_ontology.yaml`
  TIMING_RETARDED says `hc: { min: 0, max: 100 }` ("slight increase", cites GAS_WIKI §7.13). The two disagree.
- **INCOMPLETE_COMBUSTION CO:** the wiki says CO low (`06b:102`), but the ontology band is CO 0.5-5.0 (`ont:569-579`).
  The ontology band therefore holds the INCOMPLETE_OXIDATION values that the wiki splits by CO (`06b:97`).
- **INCOMPLETE_OXIDATION class:** the wiki calls it `match_class: SPECIFIC` (`06b:96`), but the ontology tags it
  `signature_type: catch_all` (`ont:555-567`).
- **Healthy idle inside fault bands:** the ontology FLAT_CAMSHAFT and TIMING_RETARDED bands both contain a healthy
  idle (GAS-NORM-001 values). This is a T-AUD-789 margin-abstention risk, the same as the accepted S11 LIB-P_100.
- **SPEC (f) title:** SPEC (f) titles GAS-VAC-001 "Vacuum leak, diluted at 2500". The Vol7 values and the line 18
  text are the FPR vacuum-diaphragm rupture (progress note A7).
- **Circular citation:** `Vol7.md` works-cited item 9 is `gaslab_suite_with_dna.csv`, our own suite. Values that cite
  only [9]: GAS-POA-001 matrix row; the idle values of GAS-WPR-001 (line 29), GAS-WVS-001 idle HC 120 (line 28) and
  GAS-ESO-001 (line 34). WVS stays VIABLE: its matrix row cites [23], and the wiki 06a:64 milder band holds HC 120.

## Decisions the task did not specify
- Gas-only rows; OBD, VIN and DTC columns blank; `active_labs` = `GAS`; `lab_decidability` = `GASLab|OBD|DTC`;
  `engine_temp`, `bank_config`, `fuel_status`, `iat`, `o2_upstream_voltage`, `upstream_o2_type` blank (the document
  does not state them). This follows the S11 LIB-P_100 pattern (note A4).
- `expected_top_fault` = the GASLab chemical-state name of the document's fault; `no_fault` for the baseline (A5).
- Family choices: FLAT_CAMSHAFT → `mechanical_wear` (a worn cam lobe, the 06a oil/mechanical atlas), not `cam_timing`.
  LEAN_MISFIRE → `misfire` (v6 PDF-HI-002). VACUUM_REGULATOR_DIAPHRAGM_RUPTURE → `rich_mixture` (v6 EXT-227).
- GAS-COV-001 band 0.40-0.80: T-AUD-833 SPECIFIC ceiling, HIGH-DNA anchor 0.80 (`10_limited_scope_confidence.md:93`).
  The row carries no DNA tier, so the loosest ceiling was chosen (A6).
- Boundary values (CO₂ 13.0, 12.0) count as inside the ontology band (A8).
- T-AUD-804 and T-AUD-833 are listed in `rulings` where `gen_case_table.py` triggers them, even where the rule does not
  move the row (804 needs O₂ > 2.0 %; FLAT_CAMSHAFT is not in the 833 set). `rulings` stays the trigger list (A9).
- DROP over FIX for GAS-LEAN-001: blanking λ (T-AUD-932) would leave an expected answer that the document does not
  decide. "When in doubt, keep a wrong expected value out."
- GAS-COV-001 kept VIABLE although FAULT_CATALYST_OVERWHELMED has a `has_catalyst` DNA gate that no v7 column carries.
  The gate has no alternative fault with the same band, and v6 has GAS-only catalyst rows (YAML-PDF_HI_006). See risks.
  GAS-ESC-001 was dropped for its DNA gate because the wiki names a different fault (HIGH_COMBUSTION_TEMP) without the
  DNA (06b:60).

## Pre-existing changes preserved
None existed: the base `git status --porcelain` was empty. No parallel-slice file appeared during the row.

## Rollback
On `audit-T-AUD-fixes-20261211`: `git revert` the paste commit, `09b21ca1` and `cc2ede4c` (newest first). The four files are new, so the revert removes
them. No other path changed.

## Remaining risks or uncertainties
- Vol7's outside citations (MOTOR, Crypton, EPA, forums) are unverified: no live web. The trust class comes from
  SPEC (f) only.
- The 7 VIABLE rows depend on the GASLab two-speed (idle + 2500) reading. Several of them (WVS, FC, LMIS) decide their
  fault from the 2500 row, so an engine that ignores the 2500 row will disagree. Under SPEC (b), that is a logic
  finding, not a label error.
- GAS-COV-001 `has_catalyst` DNA gate and GAS-NORM-001 T-AUD-789 margin abstention (see Findings and Decisions).
- `## Time` context column is `ABSENT`: no context meter is visible to the session.

## Branch and log

```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline 7f028482..HEAD
09b21ca1 docs(T-AUD-951): S14 progress note and RESULT
cc2ede4c audit(T-AUD-951): S14 viability verdicts and v7 rows (7 VIABLE, 0 FIX, 20 DROP)
b538bd19 T-AUD-949 accepted: S12 0/1/26
9d4b89cf docs(T-AUD-949): RESULT branch log
8a7c18cb docs(T-AUD-949): progress note and RESULT for S12 viability
759eaf0d T-AUD-950 accepted: S13 0/0/27
b4bc1e61 audit(T-AUD-949): S12 viability verdicts (0 VIABLE, 1 FIX, 26 DROP) and v7 row
60cfe774 audit(T-AUD-950): S13 progress note and RESULT
6ac4afed audit(T-AUD-950): S13 viability verdicts (0 VIABLE, 0 FIX, 27 DROP) and header-only CSV
```

This row's commits are `cc2ede4c` (S14.md, S14.csv) and `09b21ca1` (note, RESULT), plus one further commit that
adds this paste (RESULT only). The other lines are parallel slice rows (T-AUD-949 S12, T-AUD-950 S13) that committed
on the shared branch after BASE `7f028482`; they are not this row's and were left alone. Files per commit:

```
$ git show --stat --format=%h cc2ede4c 09b21ca1
cc2ede4c
 apps/wired/audit_tasks/testcsv_v7/slices/S14.csv |  8 +++++
 apps/wired/audit_tasks/testcsv_v7/slices/S14.md  | 44 ++++++++++++++++++++++++
 2 files changed, 52 insertions(+)
09b21ca1
 apps/wired/audit_tasks/progress_notes/T-AUD-951.md | 102 +++++++++++++++
 apps/wired/audit_tasks/results/RESULT_T-AUD-951.md | 138 +++++++++++++++++++++
 2 files changed, 240 insertions(+)
```

No commit touches `main`; nothing was pushed. `git status --porcelain` after the paste commit: reported in the chat
hand-off (it can only be read after that commit).

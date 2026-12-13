# Result

## Status
completed

## Summary
Slice C3 (F-C3-1..19) re-checked on today's tree (`audit-T-AUD-fixes-20261211` @ `84ba6b6e`). One csv row per
finding in `audit/recheck_20261213/findings_C3.csv`, and one probe per finding in `audit/recheck_20261213/probes_C3/`.
Verdict counts: **FIXED 3, PARTLY 3, STILL_PRESENT 13, OBSOLETE 0** (19 findings).

| verdict | findings |
|---|---|
| FIXED | F-C3-1 (`2f6a3871`), F-C3-2 (`bdf9b873`), F-C3-9 (`bf8b4846`) |
| PARTLY | F-C3-3, F-C3-6, F-C3-16 |
| STILL_PRESENT | F-C3-4, 5, 7, 8, 10, 11, 12, 13, 14, 15, 17, 18, 19 |

PARTLY, the part still present:
- F-C3-3: the gate is no longer constant for UI payloads (`87c366e8`), and `active_dtcs` is routed (`5c29e87f`).
  `drive_cycles_since_clear`, `throttle_pos` and `dfco_active` still have no UI producer.
- F-C3-6: an out-of-band rpm now gives `OFF_TEST_POINT` (`0d54c26f`). The RPM-only pass still gives
  STABILIZED_IDLE at 800 rpm / 80 % load, and the idle VE trigger fires (`FAULT_VE_IDLE_COLLAPSE`).
- F-C3-16: None and str no longer raise TypeError (`758fe304`). A vacuum-gauge inHg reading is still taken as
  absolute MAP (18 inHg → 60.9 kPa → `FAULT_VE_IDLE_COLLAPSE`).

## Still present (HIGH)
none. Both HIGH findings are FIXED:
- F-C3-1: `probes_C3/F-C3-1.py` → `ECT 40 volts=0.85: OBDLab lambda=None warmed=False -> CF-001 … abstained=True`. The
  same verdict comes at 0.15 V, and the report probe passes.
- F-C3-2: `probes_C3/F-C3-2.py` → production `_run_dtclab` gets a HIGH `DtcLabDnaView`. P0401 tags=[], and P0420 with
  `de_cat` gives has_catalyst=False, tags=[].

## OBSOLETE
none.

## Files changed
- `audit/recheck_20261213/findings_C3.csv` (new)
- `audit/recheck_20261213/probes_C3/F-C3-1.py` … `F-C3-19.py` (19 new files)
- `apps/wired/audit_tasks/progress_notes/T-AUD-663.md` (new)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-663.md` (new)

## Commands executed
- First action: `git status --porcelain` (empty), `git branch --show-current` → `audit-T-AUD-fixes-20261211`,
  `check_slice.py C3` → `ERROR findings_C3.csv missing`, F-C3 row count → `19`. Preconditions → `checked`.
- `PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -q -p no:cacheprovider audit/scratch/C3/test_c3_probes.py -rA` →
  `16 failed, 3 passed` (output kept outside the clone, `C:/4DApp/recheck/T-AUD-663/run.txt`).
- `$PY -I -B audit/recheck_20261213/probes_C3/F-C3-<n>.py` for n = 1..19 (each prints its evidence; exit 0).
- `git log -S '<literal>' --oneline -- <path>` and `git log --grep T-AUD-112` to find the fix commits.
- csv written with Python `csv` by `C:/4DApp/recheck/T-AUD-663/write_csv.py` (outside the clone).
- `py -m ruff check` and `--select S` on `probes_C3/` → `All checks passed!`.

## Validation evidence
- Verification step 1 → `OK slice C3: 19 findings; FIXED 3, PARTLY 3, STILL_PRESENT 13`. The previous failure
  `ERROR findings_C3.csv missing` is gone.
- Verification step 2 (`git status --porcelain`) → this row: `?? apps/wired/audit_tasks/progress_notes/T-AUD-663.md`,
  `?? audit/recheck_20261213/findings_C3.csv`, `?? audit/recheck_20261213/probes_C3/`, plus this RESULT. Parallel
  slices, not touched: `?? apps/wired/audit_tasks/progress_notes/T-AUD-661.md`, `T-AUD-662.md`, `T-AUD-664.md`,
  `?? audit/recheck_20261213/probes_C1/`, `?? audit/recheck_20261213/probes_C2_C4/`. `git diff --stat` is empty.
- Git: no commit (the task says Cowork commits each slice). `git branch --show-current` → `audit-T-AUD-fixes-20261211`;
  HEAD `84ba6b6ea49596162290df9c014cbd8761bcd485`, unchanged; `git log --oneline 84ba6b6e..HEAD` is empty.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | `check_slice.py C3` → `OK slice C3: 19 findings; FIXED 3, PARTLY 3, STILL_PRESENT 13` |
| 2 | MET | counts above; `## Still present (HIGH)`: none, with the evidence for both HIGH findings; `## OBSOLETE`: none |

## Decisions the task did not specify
- Probe form: 13 probes import and run the report's own test function from `audit/scratch/C3/test_c3_probes.py`
  (R4 "re-run the report's probe"). That file is not edited.
- A report test that now fails on a changed API or bound is not taken as evidence that the defect is present.
  F-C3-2 (`_run_dtclab` signature TypeError), F-C3-8 (`inf` now rejected) and F-C3-15 (`shrtft1=127` now out of bounds)
  each get a new probe that keeps the report's other cases.
- F-C3-3's second clause (inputs with no producer) counts as part of the defect, so the verdict is PARTLY.
- F-C3-16's remaining `KeyError` for `coolant_temp_f=None` is the same as for no coolant field at all, so it is
  not the alternate-unit defect. It is listed under `## Seen, not in scope`.
- `fix_commit` is left empty for PARTLY rows. The partial-fix commits are in `note`.

## Seen, not in scope
- `labs/obdlab`: a payload with no `coolant_temp_c` (or with `coolant_temp_f=None`) stops `translate()` with a raw
  `KeyError: 'coolant_temp_c'`, not `PIDValidationError` (`probes_C3/F-C3-16.py` last line).
- `labs/obdlab/obdlab/core/state_bucketing.py:76` RPM-only pass: 3000 rpm / 70 % load is labelled
  REGULATORY_HIGH_IDLE, outside the §8.1 load band 15–40 % (`probes_C3/F-C3-6.py`). This is close to F-C3-6 and is
  recorded in its note.

## Pre-existing changes preserved
The tree was clean at the start. The parallel slices' untracked files (above) appeared during the run and were not
touched.

## Rollback
Delete the four new paths above (all untracked). No tracked file changed.

## Remaining risks or uncertainties
- F-C3-2 is FIXED for the report's VIN (`VF7SA5FR8AW511081`, HIGH). `_build_dtc_dna_view` returns None when a
  required VIN field is unknown. Then the gates do not apply, as DTC_VOCABULARY §14.3 says for confidence NONE.
- Context use: ABSENT (no meter in this session).

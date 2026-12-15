# T-AUD-663 — findings recheck, slice C3 (progress note)

## Readiness
- (a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211` (HEAD `84ba6b6e`);
  `check_slice.py C3` → `ERROR findings_C3.csv missing`; `grep -cE "^\| (F-C3-[0-9]+) \|" audit/FINDINGS.md` → `19`.
  Preconditions → `checked`, no `MISSING`.
- (b) The check fails for the intended reason: `ERROR findings_C3.csv missing` (no csv yet).
- (c) Decisive expected value, derived independently: FINDINGS.md lines 69-87 hold F-C3-1..19 (19 rows: 2 HIGH,
  12 MEDIUM, 5 LOW) = P0 19, so step 1 must print `OK slice C3: 19 findings;`.
- (d) No contradiction or missing decision. The report's probe suite `audit/scratch/C3/test_c3_probes.py` still exists
  and runs on today's tree (`16 failed, 3 passed`), so R4 "re-run the report's probe" applies to every finding.
- (e) Teach-back: I write `audit/recheck_20261213/findings_C3.csv`, one row per F-C3 finding, with a verdict about
  today's tree from a re-run probe in `probes_C3/<id>.py`. The decisive check is `check_slice.py C3` printing
  `OK slice C3: 19 findings;` with the verdict counts.

## Assumptions worked past
- A probe in `probes_C3/` imports and runs the report's own test function from `audit/scratch/C3/test_c3_probes.py`
  where that test still measures the stated defect. It writes its own check where today's API or bounds broke the old
  probe (F-C3-2, -8, -15). The scratch probe file is not edited (skill: never edit a probe).
- A scratch test that now fails for a reason other than the stated defect (TypeError, a new bounds error) is not
  evidence that the defect is present. Those findings get a new probe.
- F-C3-16 `coolant_temp_f=None` → `KeyError 'coolant_temp_c'`: the same error comes from a payload with no coolant field
  at all, so I treat it as a missing-required-field defect outside the alternate-unit path (T-AUD-112 made None =
  absent). The None/str part of the finding is FIXED; the vacuum-gauge part keeps the verdict PARTLY.
- F-C3-3 second clause ("4 of the 8 gate inputs have no production producer") is part of the defect as the row states
  it. 3 inputs still have no UI producer, so the verdict is PARTLY and not FIXED.

## Work log
- Report probe suite re-run on today's tree: `16 failed, 3 passed` (F-C3-1, -3, -9 pass).
- Probes: 13 re-run the report's test function unchanged (F-C3-4, 5, 6, 7, 10..14, 16..19). 6 use their own check
  (F-C3-1, 3, 9 print the decisive values; F-C3-2, 8 and 15 replace a report test that now stops on a changed API or
  bound: `TypeError` from the new `_run_dtclab(dtc_inputs, vin_dna)` signature, `PIDValidationError` at `inf`,
  `PIDValidationError` at `shrtft1=127`).
- Fix commits: `git log -S` on the fix literal (F-C3-1 `2f6a3871`, F-C3-2 `bdf9b873`, F-C3-9 `bf8b4846`; partial
  fixes F-C3-3 `87c366e8` + `5c29e87f`, F-C3-6 `0d54c26f`, F-C3-16 `758fe304`).

## VERIFICATION GATE
- Step 1 `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py C3 | tail -3` →
  `OK slice C3: 19 findings; FIXED 3, PARTLY 3, STILL_PRESENT 13` (exit 0). Previous failure
  `ERROR findings_C3.csv missing` is gone.
- Step 2 `git status --porcelain` → this row: `audit/recheck_20261213/findings_C3.csv`, `audit/recheck_20261213/probes_C3/`,
  `apps/wired/audit_tasks/progress_notes/T-AUD-663.md` (and the RESULT once written). Parallel slices, left alone:
  `progress_notes/T-AUD-661.md`, `-662.md`, `-664.md`, `probes_C1/`, `probes_C2_C4/`. `git diff --stat` empty: no tracked
  file changed.

## CODE REVIEW
- `py -m ruff check audit/recheck_20261213/probes_C3/` → `All checks passed!`; `--select S` → `All checks passed!`.
- Probes are read-only: the F-C3-2 spy wraps `composition._run_dtclab` and restores it in `finally`. The F-C3-1
  probe calls `diagnose` with no patch. No probe writes a file. All runs used `-B`, and no `__pycache__` is in status.
- The scratch probe file `audit/scratch/C3/test_c3_probes.py` is unchanged.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → verification | 2026-12-13T18:17:44Z | 2026-12-13T18:22:57Z | 5.2 | ABSENT (no meter in session) |
| note + RESULT → finish | 2026-12-13T18:22:57Z | 2026-12-13T18:23:42Z | 0.8 | ABSENT (no meter in session) |

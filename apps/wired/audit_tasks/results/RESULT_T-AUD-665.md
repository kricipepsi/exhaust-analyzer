# Result

## Status
completed

## Summary
I rechecked slice D1 (19 findings, F-D1-1..19) against today's tree on `audit-T-AUD-fixes-20261211`. The verdicts are
**FIXED 6, PARTLY 3, STILL_PRESENT 10, OBSOLETE 0**. Each finding has one row in
`audit/recheck_20261213/findings_D1.csv`. Each row is backed by a probe under `audit/recheck_20261213/probes_D1/`
that was re-run on today's tree. Each probe prints `REPRODUCES` or `NOT REPRODUCED` with the decisive values.

| verdict | findings |
|---|---|
| FIXED | F-D1-1 (b0376753), F-D1-2 (014547c7), F-D1-4 (ad7f7d44, wiki side), F-D1-5 (90eb259b, wiki side), F-D1-6 (1c08d98e), F-D1-12 (7041573e) |
| PARTLY | F-D1-11, F-D1-13, F-D1-18 |
| STILL_PRESENT | F-D1-3, 7, 8, 9, 10, 14, 15, 16, 17, 19 |
| OBSOLETE | none |

## Still present (HIGH)
- **F-D1-3** (`labs/obdlab/obdlab/core/ve_engine.py:256-263`): `FAULT_MAF_CONTAMINATION` still fires at
  `REGULATORY_HIGH_IDLE`. Evidence: `C:/4DApp/.venv/Scripts/python -I -B audit/recheck_20261213/probes_D1/F-D1-3.py`
  gives `code at REGULATORY_HIGH_IDLE, VE 60, TFT 20 -> FAULT_MAF_CONTAMINATION`, but the wiki §10.3 MAF-contamination
  rows are `['`STRESS_IDLE`']` (OBDLab_KG_Wiki.md:451), so the probe prints `REPRODUCES`. The old probe
  `audit/scratch/D1/test_d1_probes.py::test_f3_maf_contamination_only_at_stress_idle` also still fails, with
  `FAULT_MAF_CONTAMINATION != VALID`.

## OBSOLETE
None. In F-D1-11 the 3 `COMLab_Horizon_Eras.md` citations are gone because `comlab/projection.py` was retired, and
nothing replaced it in the same role (0e0f2095, T-AUD-4q). That is only part of the finding, so F-D1-11 is PARTLY,
not OBSOLETE.

## PARTLY: what remains
- F-D1-11: 29 of 32 citations, over 7 of the 8 files, still name wiki files that do not exist.
- F-D1-13: `horizon.py` is fixed (it cites vinlab wiki §10.8, 56caaa14), and the comlab era table is aligned.
  Three year literals are still uncited: `switches.py:27` (2001) and `decoder.py:419/460` (1996). The YAML block at
  `04_horizon_eras.md:92-93` still overlaps at 2001.
- F-D1-18: 75 of 80 uncited literals remain. Two groups are gone: the payload trim fields (1c08d98e) and the decoder
  1990/2020 literals (1a32e3ce).

## Files changed
- `repo/audit/recheck_20261213/findings_D1.csv` (new)
- `repo/audit/recheck_20261213/probes_D1/F-D1-1.py` … `F-D1-19.py` (new, 19 files)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-665.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-665.md` (new)

Outside the clone, not in Files to touch (see the progress note, A5): `C:/4DApp/recheck/T-AUD-665/out/` holds the
script TSVs from the first exploratory run. Git Bash `/tmp/d1hdr.txt` and `/tmp/d1bodies/` hold the probe-assembly
scratch. I left both in place for the reviewer.

## Commands executed
- First action and Preconditions (both as written in the task).
- `PYTHONDONTWRITEBYTECODE=1 $PY -m pytest -q audit/scratch/D1/test_d1_probes.py -p no:cacheprovider`: 4 failed, 7 passed.
- `audit/scratch/D1/wiki_citations.py`, loaded via importlib with `OUT` set to a temporary directory (code unchanged).
- `grep -n`, `sed -n` and `git log -S '<literal>' --oneline -- <path>` for each anchor and fix commit.
- `$PY -I -B audit/recheck_20261213/probes_D1/F-D1-<n>.py` for n = 1..19.
- `py -m ruff check` and `py -m ruff check --select S` on `probes_D1/`.
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `OK slice D1: 19 findings; FIXED 6, PARTLY 3, STILL_PRESENT 10`. The earlier failure, `ERROR findings_D1.csv
  missing`, no longer appears.
- Step 2 `git status --porcelain` (2026-12-13T19:02:12Z, before this RESULT existed) printed:
  `?? apps/wired/audit_tasks/progress_notes/T-AUD-665.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-666.md`,
  `?? audit/recheck_20261213/findings_D1.csv` and `?? audit/recheck_20261213/probes_D1/`. T-AUD-666.md belongs to a
  parallel slice; I left it alone. This RESULT file adds one more `??` line. No tracked file is modified: in particular,
  `audit/scratch/D1/out/` is clean.
- ruff: `All checks passed!` for both the default rules and `--select S`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 prints `OK slice D1: 19 findings; FIXED 6, PARTLY 3, STILL_PRESENT 10` |
| 2 | MET | This RESULT gives the verdict counts (Summary), `## Still present (HIGH)` (F-D1-3) and `## OBSOLETE` (none) |

## Decisions the task did not specify
- The old D1 script writes into the tracked `audit/scratch/D1/out/`. The probes run it with `OUT` redirected to a
  temporary directory, so no tracked file is written (note A1).
- When the wiki was changed to agree with the code (F-D1-4, F-D1-5), the verdict is FIXED, because the stated defect
  (a disagreement between code and citation) no longer reproduces. The old probes still fail only because they
  hard-code the 2026-10 values (note A3).
- For population findings, a finding where some named groups are gone and others remain is PARTLY (note A4).
- The script's Windows path separators break its own-lab-wiki tie-break, which gives 19 AMBIGUOUS labels. Verdicts
  use each finding's own rows; no value-absent result depends on that tie-break (note A2).

## Pre-existing changes preserved
The untracked files of the parallel slices were not touched: at the start, the T-AUD-661/662/664 notes and
`probes_C1`, `probes_C2_C4`, `probes_C5_C6`; at the end, T-AUD-666.md. Cowork committed some of them during the run
(HEAD moved from 70383551 to 53abb273). I made no commit.

## Rollback
Delete the four new paths listed under Files changed. No tracked file was modified.

## Remaining risks or uncertainties
- F-D1-19: the report text says "88 dtclab citations". Both the 2026-10 TSV and today's run give 88 = 84 dtclab +
  4 obdlab, so the count is unchanged.
- The `fix_commit` values come from `git log -S` on the decisive literal. Where a fix touched both the wiki and the
  code, another commit may also have contributed.

## Seen, not in scope
- `audit/scratch/D1/test_d1_probes.py::test_f4_*` and `::test_f5_*` assert the 2026-10 wiki values (0.2/0.85 V and
  80 °C). The wiki has since moved to the code values, so they now fail on correct code.
- `audit/scratch/D1/wiki_citations.py:238` compares `relative_to(ROOT)` with a `/` prefix, so the own-lab-wiki
  tie-break never fires on Windows.
- `labs/comlab/comlab/schemas/vocabulary.py:318-319`: the STUCK_* comments still say < 0.2 / > 0.85 V, while the
  OBDLab wiki and code now use 0.10 / 0.90 V. This is adjacent to F-D1-10.

## Git
`git -C repo branch --show-current` → `audit-T-AUD-fixes-20261211`. I made no commit; per the task, Cowork commits each slice at review.
`git -C repo rev-parse --short HEAD` → `53abb273` (moved by Cowork's commits of other slices during the run).

# T-AUD-787 progress note — logic triage, slice S6

## First action (2026-12-14T11:53:10Z)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD && grep -c '| S6 |' audit/LOGIC_BASELINE_20261213.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-785.md
audit-T-AUD-fixes-20261211
54ce5999
22
```

`BASE` = `54ce5999`. The one `??` line is the progress note of parallel row T-AUD-785; left alone.

Preconditions: `checked`, no `MISSING` line.

Baseline of Verification step 1 (fails for the intended reason, no S6 file yet):

```
FileNotFoundError: [Errno 2] No such file or directory: 'audit/logic_20261213/triage/S6.md'
```

## Readiness challenge

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, 22 S6 rows, only a parallel-row file in `git status`.
- (b) Step 1 fails for the intended reason: `FileNotFoundError` on `triage/S6.md`.
- (c) Independent count: the 22 `| S6 |` lines of the baseline (lines 158-179) are 774 D10; 775 D5, D8; 776 D10-D13;
  777 D5-D7; 778 D7-D12; 779 D3-D7; 780 D1 = 1+2+4+3+6+5+1 = 22. Matches the expected `keys 22`.
- (d) No contradiction. T-AUD-774 D10 has no probe (area row `UNREPRODUCED`); recorded below, not a stop.
- (e) Teach-back: I create `audit/logic_20261213/triage/S6.md` with one row per S6 key, each with a disposition
  (FIX/TWIN/NOFIX) and the R1 probe result. The decisive check is step 1 printing
  `keys 22 rows 22 missing [] extra [] dupes 0`.

## Assumptions worked past

- T-AUD-774 D10 has no probe file (`ls audit/logic_20261213/probes/T-AUD-774/` has no `D10.py`; area row says
  `UNREPRODUCED`, the probe would need a network export). R1 probe column: `NOT RUN (no probe)`. Its disposition is
  judged from the source lines only.
- The S1-S3 triage files fix the column style; I follow them (twin in another slice named in the note column).

## Probe runs (R1)

All 21 probes ran once with `C:/4DApp/.venv/Scripts/python.exe -X utf8 -B audit/logic_20261213/probes/T-AUD-<area>/<D>.py`
from `C:/4DApp/repo`: 21 REPRO, 0 NOREPRO. T-AUD-774 D10: NOT RUN (no probe file). The last line of each probe is in
the `probe` column of `audit/logic_20261213/triage/S6.md`.

## Decisions

- 17 FIX, 4 TWIN, 1 NOFIX. TWIN groups: 776 D11, D12 → 776 D10 (single-state chemistry rows); 778 D11 → 775 D8
  (stale "19-value" `DTCRoutingTag` docstrings); 779 D3 → 778 D12 (raw trims mirrored since T-AUD-569). NOFIX: 777 D6
  (its inputs were never tracked: `git log --all -- apps/wired/harness/data/cases_petrol_master_v6.csv
  apps/wired/_jaeger/runs/20260527-044325/FAILURE_BLUEPRINT.md` prints nothing).
- For eight keys, the fix I recommend cannot turn the probe NOREPRO, because the probe asks for a reader or widget and
  the fix removes the dead surface or adds a "reserved" note: 776 D10, D11, D12; 777 D5; 779 D5 (ImportError);
  779 D6; 779 D7; 780 D1. The pass line names a regression test instead, and says that Cowork must re-cut the probe.
- R4: no domain number is proposed. 775 D5 aligns to the cited range P0010-P0023 (`DTC_VOCABULARY.md:150,503`). The
  alternative (P0024/P0025 are VVT codes too) is marked `needs research prompt`.

## VERIFICATION GATE

```
$ timeout -k 5 60 $PY -X utf8 -I -B -c "...step 1..."
keys 22 rows 22 missing [] extra [] dupes 0
$ git status --porcelain     (after commit 1, before the note and the RESULT)
?? apps/wired/audit_tasks/progress_notes/T-AUD-787.md
```

- Expected success: `keys 22 rows 22 missing [] extra [] dupes 0`. Seen.
- Previous decisive failure (`FileNotFoundError` on `triage/S6.md`): gone.
- Row-shape check (criterion 2): all 22 rows have 8 cells, a disposition word (Counter: FIX 17, TWIN 4, NOFIX 1)
  and a probe cell that starts with `REPRO`, `NOREPRO` or `NOT RUN` (`bad []`).

## CODE REVIEW

- Diff: one new Markdown file, `audit/logic_20261213/triage/S6.md` (commit `180fdc58`, 34 lines). No code, rule,
  area file, probe or baseline changed (R5).
- I checked the cited line numbers again with `sed -n`/`grep -n`. Two corrections were made before the commit: CT-005
  codes are at `cam_timing.json:159-160`, and CT-006 also gates on `P0024` (`:200`), now in the 775 D5 fix row. One
  table-breaking `|` in a code span (779 D4) was reworded.
- Clean: no open review item.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 | 2026-12-14T11:53:10Z | 2026-12-14T11:59:23Z | 6 | ABSENT |
| note and RESULT | 2026-12-14T11:59:23Z | 2026-12-14T11:59:47Z | 0 | ABSENT |
| total | 2026-12-14T11:53:10Z | 2026-12-14T11:59:47Z | 6 | ABSENT |

Durations from `date -u -d ... +%s` differences (whole minutes). Expected 35 min, stop rule 60 min: not reached.

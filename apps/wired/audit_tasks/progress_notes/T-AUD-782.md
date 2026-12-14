# T-AUD-782 — logic triage, slice S1

Task: `apps/wired/audit_tasks/T-AUD-782_logic_triage_s1_782(2).md` · plan: NONE · branch `audit-T-AUD-fixes-20261211` · BASE `bfe0e71b`

## Baseline (First action, 2026-12-14T11:45:15Z)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD && grep -c '| S1 |' audit/LOGIC_BASELINE_20261213.md
 M apps/wired/audit_tasks/DISPATCH.md
audit-T-AUD-fixes-20261211
bfe0e71b
25
```

Preconditions: `checked`, no `MISSING` line.

Verification step 1 before any write (expected to fail, no S1 file yet):

```
FileNotFoundError: [Errno 2] No such file or directory: 'audit/logic_20261213/triage/S1.md'
```

`apps/wired/audit_tasks/DISPATCH.md` was already modified at baseline. It is not mine and no task file names it, so
I leave it alone. It is Cowork's or a parallel row's file.

## Readiness challenge

- (a) Starting state matches the task: branch `audit-T-AUD-fixes-20261211`, BASE `bfe0e71b`, 25 S1 rows, and the
  preconditions pass. The one dirty path (`DISPATCH.md`) is outside my scope, and Verification step 2 allows it.
- (b) Step 1 fails for the intended reason: `FileNotFoundError` on `triage/S1.md`.
- (c) Independently derived expected value: `grep '| S1 |'` lists 25 keys (671 D3-D6, 672 D1-D11, 673 D1-D8,
  674 D2-D3 = 4+11+8+2 = 25), the same as `grep -c` and as the step's `keys 25`.
- (d) No contradiction or missing decision prevents the work. R4 applies to the 674 D3 voltage bound (see the note).
- (e) Teach-back: I write `audit/logic_20261213/triage/S1.md` with one row per S1 key. Each row gives FIX/TWIN/NOFIX
  and the R1 probe result, and FIX rows have a title, files, pass line and tier. The decisive check is Verification
  step 1, which must print `keys 25 rows 25 missing [] extra [] dupes 0`.

## Assumptions worked past

- A1. The probe result is the last stdout line of `$PY -X utf8 -B <probe>`, run once from `C:/4DApp/repo` with
  `PYTHONDONTWRITEBYTECODE=1`. All 25 printed `REPRO …` and exited 0.
- A2. A twin may be a key in another slice (R2 says "any slice"). The S1 key is the FIX row and the other-slice key is
  listed in its `note` column, not given a row: Step 1 counts extra keys as `extra`.
- A3. T-AUD-779 D2 (`OBDLivePayload.fuel_system_status` is required) is the schema half of T-AUD-674 D2. Removing the
  fabricated `CL` needs the payload to accept `None`, so one fix closes both. It is listed as a twin and stays within
  R3's two-module limit.
- A4. Interacting fixes stay as separate rows when the root causes are different. The `note` column names the order
  where one fix changes another key's probe input (671 D4 ↔ 672 D1; 673 D4 → 673 D5; 672 D6 ↔ 672 D7; 673 D7 ↔ 673 D8).

## Probe run (R1)

```
$ for k in …25 keys…; do timeout -k 5 60 $PY -X utf8 -B audit/logic_20261213/probes/T-AUD-$a/$d.py; done
T-AUD-671 D3 REPRO · D4 REPRO · D5 REPRO · D6 REPRO
T-AUD-672 D1..D11 REPRO (11/11)
T-AUD-673 D1..D8 REPRO (8/8)
T-AUD-674 D2 REPRO · D3 REPRO
```
25 REPRO, 0 NOREPRO, 0 errors. The last line of each run is quoted in `triage/S1.md`.
- A5 (assumption, recorded after the probe run). Criterion 3 (`git diff $BASE --stat` lists only my paths) cannot hold literally on this shared branch. Parallel
  rows T-AUD-783 and T-AUD-784 committed `S2.md`, `S3.md` and their notes and results after BASE, and `DISPATCH.md` was
  dirty at baseline. Verification step 2 allows parallel-row files. My interpretation: my commits touch only my three
  paths, checked with `git show --stat` on each commit. I record this here, not in a blocker JSON. It surfaced after
  the first edit, it is recoverable, and no work stopped.
- A6 (assumption). The table's review corrections (three cited lines or wordings, see CODE REVIEW) go into commit 2 with the note and
  RESULT, so commit 1 stays as the first S1 write.

## Dispositions

25 FIX, 0 TWIN, 0 NOFIX. Every S1 key reproduces, and no two S1 keys share a root cause. Three twins are in other
slices: T-AUD-775 D1 (S2) → 672 D6; T-AUD-673 D16 (S5) → 673 D6; T-AUD-779 D2 (S5) → 674 D2. S2's own row marks
T-AUD-775 D1 `TWIN T-AUD-672 D6`, so the two slices agree. Tiers: 12 × 1, 12 × 2, 1 × 3 (673 D1). One
`needs research prompt`: 674 D3, the narrowband upper voltage bound.

## VERIFICATION GATE

```
$ timeout -k 5 60 $PY -X utf8 -I -B -c "…Verification step 1…"
keys 25 rows 25 missing [] extra [] dupes 0          (exit 0)
$ (cell check) every S1 row has 8 cells, disposition ∈ {FIX,TWIN,NOFIX}, probe ∈ {REPRO,NOREPRO}, FIX rows have title/files/pass line/tier
rows 25 bad []
$ git status --porcelain   (before commit 2)
 M apps/wired/audit_tasks/DISPATCH.md          ← pre-existing, not mine
 M audit/logic_20261213/triage/S1.md           ← review corrections, into commit 2
?? apps/wired/audit_tasks/progress_notes/T-AUD-782.md
?? apps/wired/audit_tasks/results/RESULT_T-AUD-782.md
```
The previous decisive failure (`FileNotFoundError` on `triage/S1.md`) is gone.

## CODE REVIEW

Docs-only row: no `.py` file was edited, so py_compile, ruff and pyright are not applicable. I re-read the table
against the source with `grep -n` on each anchor and corrected three findings:
1. 672 D1: `_health_confirmation_state` starts at `:870`, not `:885`. Also, `_Observation` holds only `dtcs` and
   `pending_dtcs` (`:270-271`). Permanent DTCs and MIL must be added, and the note now says so.
2. 673 D2: the note called the ontology YAML "same module scope". Corrected: it is a separate rule file, to be added
   to the row's files if the thresholds go there.
3. 674 D3: the wiki's 0.1-0.9 V is the STUCK-clamp zone, not a reject bound. That leaves three candidate bounds. The
   1.5 V cite now carries its line (`ingestion.py:219`).
Verification step 1 was re-run after the corrections: `keys 25 rows 25 missing [] extra [] dupes 0`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action + reading + probes | 2026-12-14T11:45:15Z | 2026-12-14T11:48:10Z | 2.9 | ABSENT |
| triage table + commit 1 | 2026-12-14T11:48:10Z | 2026-12-14T11:50:25Z | 2.2 | ABSENT |
| review, note, result | 2026-12-14T11:50:25Z | 2026-12-14T11:51:38Z | 1.2 | ABSENT |

Context percentage: ABSENT (the session exposes no context meter). Minutes come from the `date -u` readings.

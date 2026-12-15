# T-AUD-938 — viability S01 (28 v6 cases) — progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-938_viability_s01_938(2).md` (plan: NONE). Branch
`audit-T-AUD-fixes-20261211`, `BASE` = `53eadc15`.

## Readiness

- (a) Starting state matches. `git status --porcelain` printed nothing; branch `audit-T-AUD-fixes-20261211`;
  `git rev-parse --short HEAD` = `53eadc15`. Preconditions printed only `checked`.
- (b) The test fails for the intended reason. Verification step 2 at base: `S01.md missing`, exit 1. Step 1 at base:
  the 28 check lines, then `28`.
- (c) Independent decisive value. From the v6 CSV (python `csv.DictReader`, not `check_case.py`): `rpm` is blank on
  28 of 28 S01 rows and every one of them carries OBD live data (`rpm blank 28 of 28 ; any OBD live present 28`).
  This agrees with `check_case.py`: `O_REQUIRED=FAIL (missing: rpm)` on 28 of 28 lines (REAL-001 and REAL-003 also
  miss `ect`). Under T-AUD-845 the OBDLab translator rejects each of these frames.
- (d) No contradiction prevents the work. One small mismatch is recorded under Assumptions (Verification step 3 text).
- (e) Teach-back. Deliverable: `slices/S01.md` with one VIABLE/FIX/DROP line for each of the 28 R1 ids, each reason
  cites a check value, a ruling or a `file:line`, plus `slices/S01.csv` with the v7 row of each VIABLE or FIX case.
  Decisive check: `check_slice.py 01` prints `verdicts 28/28 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- A1. `casesextra/diagnoseecu.md` (the source of the 17 CSV-* rows, its 100-case CSV block at lines 509-533) is not
  in the SPEC (f) table; SPEC (f) lists it under "Not mapped". I classed it `own-wiki-derived` with the SPEC (f) test:
  0 URLs (`grep -c http` = 0), no works-cited list, and the block ends with an AI prompt ("Output a Python script that
  passes all 100 cases", line 543). `library/various/diagnoseecu.md` is byte-identical (`cmp`).
- A2. No document holds the v6 rows MECH-002, MECH-003, MECH-005 and MECH-006. `grep -rlE` of the id (both `-` and
  `_` forms) and of the fault names under the three R3 roots finds only era lists (`Vol6.md`, `DtcDoc2_prepped.md`),
  a progress note, and `cases_library_v2.html` cards `MECH_00n` that describe other faults (burnt valves, head gasket,
  EGR, clogged catalyst). `ADDcasesforcvs.md` rows `era1_002/007` have the same fault names but other values. I record
  `source_path` as `none found`, and `source_trust` as `-`.
- A3. R3 step 3 (wiki ranges) was not run case by case. Every verdict was settled at step 1 or 2 by a DROP condition
  that no wiki range can reverse: no rpm in any source (T-AUD-845), no source document, an out-of-range gas value
  (T-AUD-852), cold-start scope, or a source that contradicts the row. A wiki range cannot supply a missing rpm or a
  missing document.
- A4. Verification step 3 says "no output when the slice has no VIABLE or FIX case and S01.csv holds only the
  header". The command still runs on a header-only file (`test -s` is true) and prints `0` and `exit 0`. I report that
  output as it is.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to readiness | 2026-12-15T13:41:00Z | 2026-12-15T13:46:03Z | 5 | ABSENT |
| verdicts, commit 1, verification, note | 2026-12-15T13:46:03Z | 2026-12-15T13:47:37Z | 2 | ABSENT |
| total (expected 40, stop rule 60) | 2026-12-15T13:41:00Z | 2026-12-15T13:47:37Z | 7 | ABSENT |

Minutes from `date -u` stamps (whole minutes, rounded). The clock readings seem short for the reads done, but I record
them as read. Context use is not shown to me: `ABSENT`.

## Verdicts

28 DROP, 0 VIABLE, 0 FIX (`slices/S01.md`). `slices/S01.csv` holds only the header (69 v6 columns + 6 SPEC (a)
columns = 75). Commit 1: `51301042`.

## VERIFICATION GATE

Run from `C:/4DApp/repo` at 2026-12-15T13:47:25Z, after commit 1.
- Step 1: `28`. In the final run I sent the `tee` copy to `/dev/null`. The 28 check lines were read in full at base,
  and they come from the read-only v6 file, so they are unchanged.
- Step 2: `verdicts 28/28 missing 0 dup 0 extra 0`, `csv bad 0`, exit 0. Base failure (`S01.md missing`, exit 1) is
  gone.
- Step 3: `0`, `exit 0`. The CSV has no data row (note A4).
- Step 4: `?? progress_notes/T-AUD-938.md` (this note, committed in commit 2), plus parallel-row files that are not
  mine: `progress_notes/T-AUD-939.md`, `progress_notes/T-AUD-940.md`, `testcsv_v7/slices/S02.md`.

## CODE REVIEW

No code changed. Self-review of the deliverables:
- Each S01.md line has a verdict, a source path (or `none found` with note A2), a trust class, the SPEC (d) ruling ids
  of the case and a reason that cites a check value, a ruling or a `file:line`.
- No engine run is cited. The rulings column copies the SPEC (d) line of each case.
- Risk: DROP for all 28 removes the S01 cases from v7. That follows the Context rule (keep a wrong expected value out
  of v7). The common cause (no rpm in any source, T-AUD-845) is a finding for Cowork.

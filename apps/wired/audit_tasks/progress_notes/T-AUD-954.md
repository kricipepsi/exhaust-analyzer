# T-AUD-954 — viability S17 (FF-01 .. FF-29)

Task: `apps/wired/audit_tasks/T-AUD-954_viability_s17_954(2).md`. Plan: NONE. Branch `audit-T-AUD-fixes-20261211`,
`BASE` = `040396be`.

## Readiness

- (a) Starting state matches. `git status --porcelain` listed only parallel slice files (S15/S16 slices, notes
  T-AUD-952/953); branch `audit-T-AUD-fixes-20261211`; `git rev-parse --short HEAD` = `040396be`. Preconditions
  printed `checked` and no `MISSING`/`EXISTS` line. (The parallel rows then committed their files: 3a1a2265 ..
  7e657be3 sit on the branch above BASE; they are not this row's.)
- (b) Verification step 2 at base prints `S17.md missing` (exit 1), the intended failure; step 3 prints nothing
  (`S17.csv` absent); step 1 prints its fixed line.
- (c) Independent expectation, from reading the cards before any check run: no card in `FFFT$06.md` gives a coolant
  temperature for a live frame (`grep -n -i 'ECT\b\|coolant\|warm'` finds only FF_ECT freeze-frame values, line 21
  prose and the words "Warm Engine"), no card gives a gas reading or a VIN. So T-AUD-845 must fail every trim card
  (`O_REQUIRED=FAIL (missing: ect)`; FF-25 also `rpm`), and the 4 Mode $06 cards must be `ABSENT` on all nine checks.
  R-OBD-PARTIAL then blanks every OBD column and leaves an empty row, and the cards name the trims as the deciding
  evidence, so the expected outcome is 27 DROP and a header-only `S17.csv`. `check_case.py` on the scratch draft
  agreed: 23 × `O_REQUIRED=FAIL`, 4 × all `ABSENT`.
- (d) No contradiction prevents implementation. One soft finding (F1 below, blocker JSON): with 0 CSV rows step 3
  cannot print "no output", because `check_slice.py` needs a header-only `S17.csv` and `test -s` is then true.
- (e) Teach-back: the deliverable is `S17.md` with one verdict line per R1 id (27, R1 order) and `S17.csv` with the
  v6 + SPEC (a) header and one row per VIABLE/FIX case. The decisive check is `check_slice.py 17` printing
  `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- A1. Check values come from a scratch draft of the card idle frames, `C:/4DApp/recheck/T-AUD-954/draft.csv`, built by
  `C:/4DApp/recheck/T-AUD-954/make_draft.py` (rpm 800, idle STFT/LTFT, bank 2 for FF-11/FF-18, freeze-frame values
  for FF-22..25, `dtcs` P0300 for FF-25, nothing for FF-26..29; `expected_top_fault_family=no_fault` on FF-02 and
  FF-25 so that `C_NOFAULT` runs). Outputs: `check.txt` (`check_case.py`), `rulings.txt` (`gen_case_table.py`). This
  is the S14/S16 precedent.
- A2. `rulings` of each DROP line are the `gen_case_table.py` triggers on its draft row.
- A3. The 3500 rpm trims, the deciding delta of most cards, have no v6/v7 column (v6 holds only `*_2500` gas columns),
  so they cannot enter a row in any case.
- A4. "Warm Engine" (FFFT$06.md:268, 261) is not a coolant value; R-IDLE substitutes `rpm` only, never `ect`.
- A5. F1 (soft): `S17.csv` is written header-only, so step 3 prints `0` and `exit 0` in place of "no output".

## Findings (for the RESULT)

- `FFFT$06.md:290` FF-25 freeze frame: `FF_STFT = 0%, FF_LTFT = +2% (Total: +4%)`; 0 + 2 = 2, not 4.
- `FFFT$06.md:331` FF-29 diagnoses the O2 heater warm-up time (a cold-start measurement, "before cold-start emissions
  codes surface").

## Soft finding (blocker JSON, not stopped)

- F1 `UNSATISFIABLE` (soft): task line 134 expects "no output" from step 3 when the slice has no VIABLE/FIX case, but
  `check_slice.py:50,55` needs a header-only `S17.csv`, so step 3 prints `0` and `exit 0`. Record:
  `progress_notes/T-AUD-954.blocker.json` (validator `OK`).

## VERIFICATION GATE

Run from `C:/4DApp/repo` just before commit 1 (`bac57f31`, which commits the same bytes):

```
# 1.
candidate slice: check_case runs on S17.csv in step 3
# 2.
verdicts 27/27 missing 0 dup 0 extra 0
csv bad 0
exit 0
# 3.
0
exit 0
# 4. (before commit 1)
?? apps/wired/audit_tasks/progress_notes/T-AUD-954.blocker.json
?? apps/wired/audit_tasks/progress_notes/T-AUD-954.md
?? apps/wired/audit_tasks/testcsv_v7/slices/S17.csv
?? apps/wired/audit_tasks/testcsv_v7/slices/S17.md
```

Base failure gone: step 2 printed `S17.md missing` (exit 1) at base; it now prints 27/27 and `csv bad 0` (exit 0).
Step 4 after commit 2 is in the RESULT.

## CODE REVIEW

- No code changed. `S17.md`: 27 lines, R1 order, every one `DROP` (`grep -c '| DROP |'` = 27); each reason cites
  `FF:<line>` and a check with its values or a common reason defined in the header.
- `S17.csv`: header only, byte-identical to the `S14.csv` header (`cmp` on line 1), LF, UTF-8 (as `S16.csv`).
- No expected field came from an engine run; no engine was run. Every `rulings` cell equals the `gen_case_table.py`
  output on the draft (`C:/4DApp/recheck/T-AUD-954/rulings.txt`).
- Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 and gate | 2026-12-15T14:46:06Z | 2026-12-15T14:50:02Z | 3.9 | ABSENT (no context meter in this session) |

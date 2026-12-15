# T-AUD-955 — viability S18 (FF-30 .. FFDS-1)

Task: `apps/wired/audit_tasks/T-AUD-955_viability_s18_955(2).md`. Plan: NONE. Branch `audit-T-AUD-fixes-20261211`,
`BASE` = `2c98d011`.

## Readiness

- (a) Starting state matches. `git status --porcelain` listed only `?? apps/wired/audit_tasks/progress_notes/T-AUD-954.md`
  (the parallel S17 row); branch `audit-T-AUD-fixes-20261211`; `git rev-parse --short HEAD` = `2c98d011`.
  Preconditions printed `checked` and no `MISSING`/`EXISTS` line.
- (b) Verification step 2 at base prints `S18.md missing` (exit 1), the intended failure; step 3 prints nothing
  (`S18.csv` absent); step 1 prints its fixed line.
- (c) Independent expectation, from reading the cards before the check run: the 14 Mode $06 cards
  (`FFFT$06.md:333-427`) give only a Mode $06 test value and limit, which no v6/v7 column holds; the 3 app cases
  (`FFFT$06.md:531-565`) give a DTC and at most one or two freeze-frame values; the 8 GDM profiles give ranges, not
  a reading; FFDS-1 (`FF+$06DS.md:88`) gives a freeze frame with no gas and no live frame. So every draft row must
  print `ABSENT` on all nine checks, and no card can fill a gas or live-OBD input. `check_case.py` on the scratch
  draft agreed: 26 rows, 26 × 9 `ABSENT`, 0 `FAIL`.
- (d) No contradiction prevents implementation. One soft finding (F1, the S17 precedent): with 0 VIABLE/FIX cases,
  step 3 cannot print "no output", because `check_slice.py` needs `S18.csv` to exist (it reports `S18.csv missing`
  as a bad CSV) and a header-only file makes `test -s` true. I write `S18.csv` header-only; step 3 then prints `0`
  and `exit 0`.
- (e) Teach-back: the deliverable is `S18.md` with one verdict line per R1 id (26, R1 order) and `S18.csv` with the
  v6 + SPEC (a) header and one row per VIABLE/FIX case (none here). The decisive check is `check_slice.py 18`
  printing `verdicts 26/26 missing 0 dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- A1. Check values come from a scratch draft of the card values, `C:/4DApp/recheck/T-AUD-955/draft.csv`, built by
  `C:/4DApp/recheck/T-AUD-955/make_draft.py` (FF-APP1 `dtcs` P0303; FF-APP2 `dtcs` P0299, `ff_load` 85; FF-APP3
  `dtcs` P0171, `ff_stft_b1` 15, `ff_ltft_b1` 18; FFDS-1 `dtcs` P0304, `ff_load` 75, `ff_rpm` 2600, `ff_ect` 92,
  `ff_stft_b1` 2; every other card blank). Outputs: `check.txt` (`check_case.py`), `rulings.txt`
  (`gen_case_table.py`). This is the S14/S16/S17 precedent.
- A2. `rulings` of each DROP line are the `gen_case_table.py` triggers on its draft row (841, 932, 811 on every
  blank row; plus 822 where `dtcs` holds P0303/P0304).
- A3. A GDM range (for example rich CO 1.5-10.0, `Gas Lab  DTC Code Matching (1).md:43`) is not a reading. Picking
  a value inside it would be an author-invented input, not a document value (R5 "from the document values"), so no
  GDM row is written.
- A4. The GDM gas statements cite works-cited [4] `gas_lab_wiki.md` (line 160), our own wiki: circular evidence even
  though the file is `primary-cited` in SPEC (f).
- A5. The GDM text also sits in `casesextra/Vol4.md:39-184` and `TestSuite/DTC/DtcDoc_prepped.md:115-258`
  (`grep -rl` R3 step 1); both copies carry the same ranges and no reading, so they add no value.
- A6. FF-APP3 also sits in `library/cases/DTCcase2.md` (own-wiki-derived, SPEC (f) maps it to `FFFT$06.md`).

## Findings (for the RESULT)

- `FFFT$06.md:550` FF-APP2: `ΔLoad = 1.0 bar Max − 0.85 bar Engine Load` subtracts a load percentage (85 %)
  from a pressure limit (bar): a unit error.
- `FFFT$06.md:413` FF-43 repeats a word: `Relative Crankshaft Acceleration Acceleration`.
- `FFFT$06.md:351-355` FF-33 measures the secondary-air pump "on cold start" (cold-start monitor).
- No `wiki-dispute`: every GDM range that has a wiki band overlaps it (rich CO 1.5-10.0 vs 05:123 CO > 1.5; lean
  O₂ 1.5-5.0 vs 05:124 O₂ > 2.5; misfire HC 800-2000 vs 05:125 HC > 1000; catalyst CO > 0.8 vs 05:133 CO 0.5-0.9
  and 05:136 CO > 1.0; POA HC > 2000 vs 06a:144 HC > 500).

## Blocked

Not blocked. One soft finding (F1, readiness (d)) is in `T-AUD-955.blocker.json` (`stopped: false`).

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `2486d4d6`, 2026-12-15T14:52Z.

| step | expected after | printed | status |
|---|---|---|---|
| 1 | `candidate slice: check_case runs on S18.csv in step 3` | `candidate slice: check_case runs on S18.csv in step 3` | PASS |
| 2 | `verdicts 26/26 missing 0 dup 0 extra 0`, `csv bad 0` (base: `S18.md missing`) | `verdicts 26/26 missing 0 dup 0 extra 0` / `csv bad 0` / exit 0 | PASS; the base failure `S18.md missing` is gone |
| 3 | number of CSV data rows, then `exit 0` | `0` / `exit 0` | PASS (F1: header-only CSV, so `0` in place of "no output") |
| 4 | nothing for this row's files after its commits | before commit 2: ` M .../slices/S01.csv`, `?? .../progress_notes/T-AUD-957.md` (a parallel row's files, left alone) plus this row's note, blocker record and RESULT | see RESULT for the final run |

## CODE REVIEW

- No code changed. Scope: `git show --stat 2486d4d6` lists only `slices/S18.md` (46 lines) and `slices/S18.csv`
  (1 line), both in `### Files to touch ###`.
- Every `S18.md` reason cites a source `file:line`, a check status or a wiki/ontology `file:line`; I re-read the
  cited lines with `sed -n` / `grep -n` and corrected two numbers before the commit (FF-APP1 diagnosis line 538;
  works-cited [4] line 160).
- `S18.csv` is byte-identical to `S16.csv` (`cmp` silent), the accepted header-only precedent; its header equals
  v6 + SPEC (a) columns (`check_slice.py` `csv bad 0`).
- No engine run, no `D:/` write, no ledger edit. The scratch draft lives in `C:/4DApp/recheck/T-AUD-955/`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| read task, SPEC, sources; draft and checks | 2026-12-15T14:48:34Z | 2026-12-15T14:50:53Z | 2 | ABSENT |
| write note, S18.md, S18.csv; verify; commit 1 | 2026-12-15T14:50:53Z | 2026-12-15T14:52:56Z | 2 | ABSENT |
| blocker record, note blocks, RESULT, commit 2 | 2026-12-15T14:52:56Z | 2026-12-15T14:54:09Z | 1 | ABSENT |

Minutes are `(end − start)/60` by `date -u +%s` arithmetic, floored. Context use is not exposed to me: `ABSENT`.

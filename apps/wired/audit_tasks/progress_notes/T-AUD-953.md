# T-AUD-953 — viability S16 (NS-C04 .. NS-D20)

Task: `repo/apps/wired/audit_tasks/T-AUD-953_viability_s16_953(2).md` (plan: NONE). Branch
`audit-T-AUD-fixes-20261211`, BASE `b538bd19`.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, HEAD `b538bd19`; `git status --porcelain` shows
  only parallel-row files (`progress_notes/T-AUD-951.md`, `slices/S14.csv`, `slices/S14.md`). Preconditions print
  `checked` with no `MISSING` or `EXISTS` line.
- (b) Base fails for the intended reason: Verification step 2 prints `S16.md missing` (exit 1); step 3 is skipped
  (no `S16.csv`).
- (c) Independent expected value: SPEC (e) line 435 lists 27 ids, so step 2 must print `verdicts 27/27 missing 0 dup 0
  extra 0` and `csv bad 0`. The draft check (A1) prints all nine checks `ABSENT` on 27/27 rows and no card gives a gas
  value, so I expect 0 VIABLE, 0 FIX, 27 DROP. Then `S16.csv` holds the header only, and step 3 prints nothing.
- (d) No contradiction prevents implementation. SPEC (g) R-STATE, R-IDLE and R-OBD-PARTIAL apply; S13 (T-AUD-950)
  ruled the same kind of card (crank-no-start, DTC + freeze frame + Mode $06 only) DROP on N and K.
- (e) Teach-back: write `S16.md` with one verdict line per S16 id and `S16.csv` with the v6 + SPEC (a) header and a
  row for each VIABLE or FIX case. The decisive check is `check_slice.py 16`, which must print `verdicts 27/27 missing 0
  dup 0 extra 0` and `csv bad 0`.

## Assumptions worked past

- A1. Scratch draft `C:/4DApp/recheck/T-AUD-953/draft.csv` (v6 + SPEC (a) header) holds each card's values as
  written: DTCs in `dtcs`, and the freeze-frame values in `ff_rpm`, `ff_ect`, `ff_load`, `ff_map`, `ff_stft_b1` and
  `ff_ltft_b1`. Every row has `primary_symptom=non_starter` and `fuel_type=petrol`. The freeze-frame MAF (NS-D20 0.0
  g/s) and IAT (NS-D04 15 °C, NS-D17 32 °C) have no freeze-frame column. I left them out because the live `maf`/`iat`
  columns are another moment (R-IDLE). This is the same mapping as the S13 draft (`C:/4DApp/recheck/T-AUD-950/draft.csv`).
  `check_case.py` on the draft: exit 0, 27 rows, 27 × 9 `ABSENT`, 0 PASS, 0 FAIL (`C:/4DApp/recheck/T-AUD-953/checks.txt`).
  `gen_case_table.py` on the draft gives `831, 841, 932, 788, 811` for all 27 rows (`.../rulings.txt`). That set goes
  in the `rulings` column of each verdict line.
- A2. NS-D04 ("Leaking Cold Start Injector") is not counted as a cold-start diagnosis. The card diagnoses a flooded
  engine and gives no ECT and no cold condition. NS-D20 is counted as one ("During a cold-start crank", ECT 18 °C,
  `NonStartCases.md:388-389`). The verdict is DROP either way.
- A3. Second-source search: `grep -rli` over the six primary-cited article folders (`library/cases/{fuel-trim,
  general-diagnostics,ignition-timing,misfires,oxygen-sensors,vacuum-systems}/`) for every DTC on the cards, for
  "no start"/"crank", and for the named components. It found no case values. The only near hit is the general rule that
  cranking vacuum is at least 3-5 inHg and that its absence points to a broken timing belt or chain
  (`vacuum-systems/vacuum.md:54`). That rule gives no gas value and decides no expected field.

## Verdicts

0 VIABLE, 0 FIX, 27 DROP (`slices/S16.md`); `slices/S16.csv` holds the v6 + SPEC (a) header only (75 columns,
byte-identical to the `S13.csv` header line, CRLF). Common reasons N (no gas value, no live OBD frame), K (T-AUD-831
cranking → UNCLASSIFIED; the GASLab cranking rule needs gases), W (own-wiki-derived, no primary second source);
B (`basic`) on 17 ids; NS-D20 also out of scope (cold-start crank).

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `72faaf69`:
- Step 1: `candidate slice: check_case runs on S16.csv in step 3` (base and after identical).
- Step 2: base `S16.md missing` (exit 1); after `verdicts 27/27 missing 0 dup 0 extra 0` and `csv bad 0` (exit 0).
- Step 3: after `0` then `exit 0`. `S16.csv` holds the header only; `grep -c` prints the data-row count `0` rather
  than nothing (`check_case.py` printed no row).
- Step 4: `git status --porcelain` shows no S16 line after commit 1; the remaining lines belong to the parallel row
  T-AUD-952 (`progress_notes/T-AUD-952.md`, `slices/S15.csv`, `slices/S15.md`) and to this note (until commit 2).
- Previous decisive failure absent: `S16.md missing` no longer prints.

## CODE REVIEW

No code changed. Commit `72faaf69` touches exactly `slices/S16.md` and `slices/S16.csv` (`git show --stat HEAD`:
2 files, 55 insertions). Every verdict line cites `NS:<line>`; I re-read the cited lines 251, 271, 309, 333, 347,
348 and 382 against the reasons. The v6 claim "274 of 274 rows have gas values" was counted with a `csv` one-liner
(hc, co, co2, o2 all non-blank: 274). No engine run is cited. Nothing in `check_case.py`, `SPEC.md`, `labs/` or `D:/`
was edited.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, reading, draft checks | 2026-12-15T14:42:35Z | 2026-12-15T14:45:02Z | 2.5 | ABSENT |
| verdicts, verification, commit 1 | 2026-12-15T14:45:02Z | 2026-12-15T14:46:36Z | 1.6 | ABSENT |
| note, RESULT, commit 2 | 2026-12-15T14:46:36Z | 2026-12-15T14:47:19Z | 0.7 | ABSENT |
| **total** | 2026-12-15T14:42:35Z | 2026-12-15T14:47:19Z | 4.7 | ABSENT |

Minutes computed with a Python `datetime` difference from the `date -u` readings. Context percentage is not exposed
to the session (ABSENT).

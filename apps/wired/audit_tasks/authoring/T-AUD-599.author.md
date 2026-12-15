# T-AUD-599 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: T-AUD-566 (`results/RESULT_T-AUD-566.md`, `results/T-AUD-566_open_slices.csv`). Tier 2 (bounded rulings from
a fixed library): Opus 5.5 medium headless while agy is out (memory 2026-12-09); Plan NONE. A ruling row with no code:
the reviewer re-runs the checker and samples the quotes. Copy of the T-AUD-594 template for slice 6.

### Verified context ###
1. `results/T-AUD-566_open_slices.csv` slice 6: 21 anchors in 21 facts (First action command, 2026-12-12).
2. RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (`head -1`).
3. `local_ruling/check_slice_566.py T-AUD-599 1` on the base: `FAIL slice 6: 21 error(s)` (no rows yet), so step 1 can
   fail on the pre-state (per fact: `FAIL slice 6: 21 error(s)`). `facts.py` allows one ruling per fact (T-AUD-566 correction 8ca53922). `slice 9`: `FAIL no anchors in slice 9`, exit 2.
4. `lib_search.py query 'catalyst light-off CO'` fails with `sqlite error: no such column: off`: a hyphen needs double
   quotes (R1).

### Rulings and the tradeoff that lost ###
- The slice rows rule from the library only and leave OPEN what it does not answer; Cowork writes one research prompt
  for all OPEN facts after the six slices. Lost: a prompt per slice (six prompts for the operator to run, with overlap).
- No wiki or code edits: a CONTRADICTED row becomes a fix row. Lost: fix in place (mixes ruling and fixing; one
  deliverable per row).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base: `FAIL slice 6: 21 error(s);` (the pre-state fails) |
| step 1 | SIMULATED | 21 OPEN rows appended (one per fact), then reverted: `OK slice 6: 21 facts; OPEN=21` |
| step 2 | SIMULATED | same simulation, `facts.py build` then `check`: `OK facts: 2079 facts` |
| step 3 | DEFERRED | status counts printed |
| step 4 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Writes RULINGS.csv, FACTS.csv and FACT_MEMBERS.csv. Not parallel with T-AUD-577 (its R4 builds facts), T-AUD-575 or
another slice row: one facts build at a time.

### Progress hook ###
T-AUD-599: slice 6 (21 anchors, 21 facts) ruled from the local library; OPEN allowed; checker OK.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch.

### Correction history ###
(none)

- 2026-12-12: R3 fix_value corrected before dispatch (B44, from T-AUD-594): `facts.py` needs a fix_value on every PARTLY and CONTRADICTED row.

### Review ruling (2026-12-12, Cowork) ###

Verification re-run: `OK slice 6: 21 facts; CONTRADICTED=1 OPEN=13 PARTLY=7`, `OK facts` (CONTRADICTED 2, OPEN 108). All 8
quotes found at their library lines. W0544 CONTRADICTED kept: re-derived, 20 % air gives CO+CO2 0.8 x 15 = 12 % and O2
about 4.2 %, sum about 16 % inside [14,18]; dilution moves the sum toward 20.9 slowly. Fix row T-AUD-605. Score 5.

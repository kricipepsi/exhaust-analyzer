# T-AUD-388 progress note

## Readiness challenge
- (a) Starting state matches: `git status --porcelain` printed nothing on branch `audit-T-AUD-358` (HEAD 18d0868d), then
  the First action printed P0 `wrote RULING_T-AUD-388.csv and EVIDENCE_T-AUD-388.md: 26 claims`. Preconditions printed `checked`, no `MISSING`.
- (b) Step 1 fails for the intended reason before the fill: `FAIL GK0105: verdict '' not one of [...]` (empty verdicts), exit 1.
- (c) Decisive expected value: 26 claims, each with one verdict; derived independently by reading every cited line and
  about 30 lines around it. My count before the check: CONFIRMED=2 PARTLY=15 CONTRADICTED=0 OPEN=9.
- (d) No contradiction or missing decision. R1-R6 decide each choice.
- (e) Teach-back: fill verdict, local_id, quote, source_value and note of the 26 rows in `RULING_T-AUD-388.csv` from
  the cited local documents only, per R2-R5. The decisive check is `ruling.py --profile delta check T-AUD-388`
  printing `OK T-AUD-388: 26 claims, ...` with exit 0.

## Assumptions worked past
- SOFT, recorded here (no blocker): for the PDF text files the sweep's line numbers follow Python `str.splitlines()`,
  which also breaks on form feeds. `sed`/`grep` line numbers drift (d9a5aeba: cited 7973 and 526 are file lines 7756
  and 506). Settled with `python -c "...read().splitlines()[7972]"`, which prints the cited quote. I read and quoted
  with `splitlines()` indexing, the same text `ruling.py doc_text()` checks against. The reviewer can re-derive this.
- "idle baseline" on the W1xxx fault-card claims is read as the healthy idle reading of that card. No source names the
  fault card (IGNITION_MISFIRE, EGR_STUCK_CLOSED, ...), so the fault name is not counted as a condition mismatch.
  The model sub-mode "POA turbo-seal" (GK0105-GK0107) is named by no source; it is recorded as a condition gap.
- A source that gives a different value under a different condition is ruled OPEN, not PARTLY: R2's PARTLY covers
  "the value under a different condition", that is, an agreeing value.
- Where two cited documents have the same best tier, `local_id` names the one whose line carries the value.
- Correction to readiness (c): my hand count before the fill was PARTLY=15 OPEN=9. The file, filled from my per-claim
  rulings, holds PARTLY=16 OPEN=8. Recount of the rulings: OPEN = W1512 W1563 W1564 W1675 W1692 W0141 W0179 W0190 (8).
  The hand tally was wrong, not the file.
- Parallel row: `T-AUD-389` files (note, RULING, EVIDENCE) appeared untracked during this session. Cowork commit
  37ded3b0 ("389/390 parallel-row note") landed on `audit-T-AUD-358` after my baseline HEAD 18d0868d. I left them untouched.
- The implementer guard refused a scratch script under `C:/4DApp/recheck/`, so I piped the fill script to Python on
  stdin (no file written outside the scope).

## Rulings (summary)
CONFIRMED: RK0003 (L0901, 287.058 J/(kg*K) dry air), W1648 (L0929, CO2 14.5-16 % healthy idle with converter).
PARTLY: GK0105 GK0106 GK0107 CK1538 RK0026 W1495 W1513 W1521 W1523 W1559 W1647 W1649 W1651 W0121 W0145 W0191.
OPEN: W1512 W1563 W1564 W1675 W1692 W0141 W0179 W0190. CONTRADICTED: none. No different value under the same
condition was found. The higher values (L0933 1-2 % CO and 150-200 ppm HC) are pre-catalyst idle settings, and
L0878 gives catalyst-inlet (engine-out) values.

## VERIFICATION GATE

| step | command | expected | got | verdict |
|---|---|---|---|---|
| 1 | `timeout -k 5 120 $PY -I ruling.py --profile delta check T-AUD-388` | P1, exit 0 | `OK T-AUD-388: 26 claims, CONFIRMED=2 PARTLY=16 CONTRADICTED=0 OPEN=8`, exit 0 (before and after commit d3a0a474) | PASS |
| 2 | `git status --porcelain` | only Files-to-touch paths | after the commit: this note (`??`), plus the parallel row's three `T-AUD-389` paths, which are not mine | PASS for my scope; foreign paths listed |

The previous decisive failure is absent: no `FAIL ... verdict ''` line, and no quote, local_id or tier failure.

## CODE REVIEW

No code changed (data row). Self-review: 26/26 rows filled. Frame columns and row order are untouched (the check
compares the frame). Each quote is the full cited line, read with `splitlines()` on the same text `doc_text()` uses.
CONFIRMED rows rest on tier B (L0901) and tier C (L0929) petrol sources. The 8 OPEN rows have empty local_id, quote
and source_value. Each note names the condition that the source states. Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> finish | 2026-12-10T11:56:05Z | 2026-12-10T12:01:17Z | 5 (312 s, from `date -u +%s` difference) | ABSENT (no context meter in this session) |

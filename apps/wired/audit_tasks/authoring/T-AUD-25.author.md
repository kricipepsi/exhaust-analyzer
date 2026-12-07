# T-AUD-25 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: handoff 20261116_1408 queue item 1 (`T-AUD-23k2`, blocked on Firecrawl credits). Credits measured 2026-12-05:
`Credits: 916 / 1,000`. Tier 2 (pattern-following re-run of the T-AUD-23k recipe on 8 ids): no survey, `Plan: NONE`.
Route: agyloop is not running (process list, 2026-12-05), so the header's claude launch line (Opus medium) runs it.

### Verified context ###
1. **Scope: 8 ids, all UNSOURCED with a `Firecrawl HTTP 402` note.** `grep -E '^(CK0237|...|CK0285),' verdicts.csv |
   grep -c 'HTTP 402'` = 8 on `bc760b2`.
2. **The checker rejects a duplicate verdict** (`check_verdicts.py:92-95`), so R1 replaces rows in place.
3. **Eleven earlier scopes OK** (P3), run on `bc760b2`.
4. **Four more rows cite the outage** (CK0552, CK0556, CK0563, CK0568, PARTLY): registered as T-AUD-26, out of scope
   here (one row = one unit).

### Rulings and the tradeoff that lost ###
- **Renumbered `T-AUD-23k2` → `T-AUD-25`.** `23k2` does not match the task-ID pattern (`\d+[a-z]?`) and the
  integer-ID rule (operator 2026-11-25) gives the next free number. Lost: keeping the registered name.
- **Replace in place, not append.** The checker forbids two verdicts per claim. Lost: a supersede column (new mechanism).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | pre-state `VERDICTS OK scope=T-AUD-25.txt claims 8` (P2) |
| step 2 | RAN | the eleven P3 lines |
| step 3 | SIMULATED | CK0237 replaced in a scratch edit: outage count 7, diff ids `CK0237`, sources `0`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-25: re-verify 8 outage claims.

### Cold read ###
cold read 2026-12-05: skipped, not triggered (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)

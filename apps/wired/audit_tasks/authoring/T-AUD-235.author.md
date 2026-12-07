# T-AUD-235 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: crosscheck sheets (a written list): comlab 41, obdlab 3, dtclab 1, vinlab 1 MISMATCH rows with no
`closing_status`, all fix groups G1-G15 done (PROGRESS T-AUD-60..92). Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 2.

### Verified context ###
1. **IDS** (Cowork query: MISMATCH rows of comlab/obdlab/dtclab whose code claim is in a `mismatch_triage.csv` pair of
   class IMPACT or ROUND): 15 ids. The other comlab rows: TIER 27, NOT_SAME 3 (note only by FIX_PLAN_MISMATCH).
2. Stale registers seen: CW0082 `0–100` vs wiki line `0–200`; OW0023 `−40–80` vs line `−40 | 140`; CW0079
   `−200…+200` vs line `−200…+198.4` (T-AUD-166/231 re-value these three).
3. **P1** `recheck_mismatch.py <IDS>` → `RECHECK FAIL 15 of 15`; **P3** `GATES OK 19` (MEASURED).
4. `crosscheck.py check` does not compare `wiki_value` with the register (its check tests coverage, verdict set,
   wiki_claim existence and notes), so the edits cannot break P3 by value.

### Rulings and the tradeoff that lost ###
- Re-verdict, no fix. Lost: fixing the residual differences here (each needs its own ruling or source).
- `closing_status` untouched (it belongs to the GASLab closing register). Lost: a new closing value per row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
Rehearsed 2026-12-08 on the clone `C:/4DApp/recheck/sim-repo` (1eb007b6) with `C:/4DApp/recheck/preauthor-20261207/sim_235.py` (sheet values set to the registers, verdict by numbers, note with T-AUD-235), `AUDIT_REPO` set to the clone.
| step 1 | RAN / SIMULATED | before `RECHECK FAIL 15 of 15`; after `RECHECK OK 15` |
| step 2 | RAN / SIMULATED | after `GATES OK 19` (crosscheck sheets OK) |

### Exclusivity ###
Runs alone on `fix/T-AUD-235`, after T-AUD-166 and T-AUD-231.

### Progress hook ###
T-AUD-235: 15 IMPACT/ROUND MISMATCH rows re-checked (MATCH where sides now agree; rest carry a ruling); RECHECK OK 15.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

# T-AUD-234 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: split from T-AUD-166 (gas references; "LLD:302 vs DLD:173 cold lambda"). Surveyed on `fix/T-AUD-221`
(1eb007b6). Tier 2: classification needs judgment, no edit outside two CSVs.

### Verified context ###
1. The 10 gas/trim claims (suspect text, rg): OD0785 CO engine-out ~0.65 vs W0187 up to 1.5; OD0786 CO post-cat
   < 0.10 vs W0192 < 0.3; OD0788 HC engine-out ~250 vs closing W0176 ≤ 300; OD0791 O2 post-cat < 0.5 vs W0206 ≤ 0.35;
   OD0794 CO2 post-cat 14.5–16 vs closing W0197 14.5–15.5; OD0795 CO2 without cat 12–14 vs W0199 ≥ 13; OD0802 CO
   healthy tailpipe < 0.5 vs W0192 < 0.3; OD0804 O2 healthy 0.0–0.5 vs W1088 0–0.35; OD0805 same_as OD0794; OD0808
   trim saturation −15 to −25 vs CW0089 > ±25.
2. OD0377 (LLD:302 cold-engine default λ 1.0) and OD0429 (DLD:173 valid range [0.7, 1.3], same_as OD0042): the
   T-AUD-166 ledger names them as a doc-internal disagreement; 1.0 lies inside [0.7, 1.3], so it may be NOT_SAME.
3. **P1**: `triage_rows_check.py <IDS>` → `TRIAGE FAIL errors 12`; `slice_check.py <IDS>` → `SLICE FAIL open 12 of 12`;
   **P4** `GATES OK 19` (MEASURED).
4. The checker on an old row (CD0148) reports line drift (308 vs 314): old rows are not re-checked by this row.

### Rulings and the tradeoff that lost ###
- Triage first, no edit. Lost: let the implementer edit docs to the wiki values (wiki gas values are recorded, not
  verified: HANDOFF_20261207_2258 "What to distrust").

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
Rehearsed 2026-12-08 on the clone `C:/4DApp/recheck/sim-repo` (1eb007b6; the app tree was not touched) with `C:/4DApp/recheck/preauthor-20261207/sim_234.py` (12 placeholder NOT_SAME rows + `RULED TRIAGED:` notes), `AUDIT_REPO` set to the clone.
| step 1 | RAN / SIMULATED | before `TRIAGE FAIL errors 12`; after `TRIAGE OK 12` |
| step 2 | RAN / SIMULATED | before `SLICE FAIL open 12 of 12`; after `SLICE OK 12` (TRIAGED keeps same_as) |
| step 3 | RAN / SIMULATED | after `GATES OK 19` |

### Exclusivity ###
Runs alone on `fix/T-AUD-234`, after T-AUD-233 (same claims CSV).

### Progress hook ###
T-AUD-234: 12 OBDLab gas/trim/cold-λ claims triaged (G22/G23); TRIAGE OK 12, SLICE OK 12; Cowork rules fixes next.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

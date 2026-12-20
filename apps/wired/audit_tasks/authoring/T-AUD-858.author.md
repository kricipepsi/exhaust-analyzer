# T-AUD-858 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger rows T-AUD-858 (678 D1) and T-AUD-860 (678 D3), with the Cowork scope ruling of 2026-12-14. One fix
covers both: R2 raises before any horizon or O2 type is derived, so 860 is superseded by this row. Tier 3, Plan
REQUIRED, lane gemini-4-neon-high. Survey: `recheck/scratch/preauth_20261219/survey_dtc_vin.md` §2-3 (HEAD 841ee862).

### Verified context ###
1. `D1.py` on HEAD: `REPRO D1 WDD1770441J098476 model_year=None euro=None resolved_horizon=HORIZON_LEGACY ...`.
2. decoder.py:611-613 raises `YearOutOfScopeError` only for a decoded year outside 1990-2010; :727 `horizon =
   _year_to_horizon(model_year) if model_year is not None else Horizon.LEGACY`; :414 and :456 pass 2000 to
   `derive_upstream_o2_type` for a None year.
3. `_resolve_year` returns None for year chars 0/U/Z and for type-code WMIs with digits in vin[3:9].
4. WDD1770441J098476 decodes: model_year None, HORIZON_LEGACY, PARTIAL, PORT_INJECTION, NARROWBAND.
5. The UI catches `YearOutOfScopeError` (app.py:351) for basic mode; composition re-exports it (:86).
6. No probe D3.py exists for T-AUD-678 (triage S4.md:6). Suites at 841ee862: vinlab `448 passed, 8 skipped`, wired
   `327 passed`, ui `171 passed`; v7 `Accuracy Cases: 122/274 passed (44.53%)`.

### Rulings and the tradeoff that lost ###
- Year-less VIN = basic mode, by raising the existing out-of-scope error. Lost: a new mode field on VinDNA (new
  contract for every consumer); lost: infer the era from the engine row (a research question, and the operator scoped
  full mode to a known year). Cost: every type-code VIN (Mercedes) with no year goes to basic mode.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | NEW; (a)(b) raise, (c) decodes |
| step 2 | RAN | `REPRO D1` on HEAD (fact 1) |
| step 3 | RAN | `448 passed, 8 skipped` |
| step 4 | RAN | `327 passed` |
| step 5 | RAN | `171 passed` |
| step 6 | RAN | `122/274` |
| step 7 | DEFERRED | empty after the commits |

### Exclusivity ###
labs/vinlab (decoder.py, wiki 10, unit tests), wired/ui test re-pins. Not with T-AUD-704 (switches.py, same domain)
or the T-AUD-986 rows (apps/ui tests).

### Progress hook ###
T-AUD-858: year-less VIN raises YearOutOfScopeError (basic mode); 860 superseded by it.

### Cold read ###
skipped, plan-gated.

### Correction history ###
(none)

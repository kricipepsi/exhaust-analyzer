# T-AUD-587 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: the T-AUD-587 survey (ledger) and variant 2 (`C:/4DApp/recheck/T-AUD-587/variant2.py`). Tier 3 (guard logic):
Opus 5.5 medium headless; Plan NONE (two small edits, measured as variant 2); Codex reviews the result.

### Verified context ###
1. At BASE 4465dfa1: `grep -n` finds P0 once (integration_shim.py:1083, C2 block) and P1 once (:973, first statement
   of `_score_rule`, def at :971).
2. Trace (`C:/4DApp/recheck/T-AUD-587/trace.py CASE-015`): CF-002 pruned with `override` / `signal_pack_precedence`,
   i.e. `_score_rule` returned None while the raw rule fires. The C2 block returns None for CF-002 unless
   `catalyst_index_ratio > 0.75`.
3. Runs: base `20261212_111515` (yardstick AUD585); variant 1 (NF-001 guard only) `20261212_112046`: CASE-015 and
   EXT-232 -> OPTIMAL_HEALTH 0.0, EXT-233 -> VL-001; variant 2 (both edits) `20261212_112206`: the P2 lines only,
   fault_family failures 62 -> 61, fault_code 91 -> 90, state 5 -> 2.
4. Probe at BASE (`_score_rule` on the R3 observations): NF-001 0.93 for `_CLEAN` alone, + longft1 14, -12, 10, 6.9,
   + longft2 14; CF-002 None and CF-001 None on `_C2`.
5. GATING rows fail closed on missing data (integration_shim.py module docstring, firing predicate), so a trim row in
   `no_fault.json` would stop NF-001 on rows with no trims; hence a disqualifier in code.

### Rulings and the tradeoff that lost ###
- Disqualifier in `_score_rule` for NF-001 only. Lost: a GATING trim row in `no_fault.json` (fails closed on rows with
  no trims); NF-002 left alone (its case is a false lean DTC, where trims may be raised).
- CF-002 out of the C2 list. Lost: a C2 masking state (no row needs it; CF-002's own rows carry the evidence).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `passed`, no `failed` (base comlab plus R3 tests) |
| step 2 | DEFERRED | `passed`, no `failed` (base `212 passed`, 2026-12-12 after T-AUD-585) |
| step 3 | SIMULATED | variant2 run `20261212_112206`: counts block printed |
| step 4 | SIMULATED | variant2 vs base: the three P2 lines, `compared 314` |
| step 5 | DEFERRED | four `CLAIMS OK` after R5 |
| step 6 | DEFERRED | `OK facts` after R5 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `integration_shim.py`, the comlab-code register and the facts files. Parallel with Cowork data rows that edit
only `cases_petrol_v7.csv`, the yardstick and PROGRESS.md. Not parallel with T-AUD-588 or T-AUD-590 (shim rows) or a
FACTS.csv row.

### Progress hook ###
T-AUD-587: NF-001 trim disqualifier + CF-002 out of C2 list; CASE-015 FAIL->PASS expected, nothing else moves.

### Cold read ###
skipped, plan-gated: no trigger fired at first dispatch. Correction 1 (patched task): DELTA read, haiku, 0 findings; its one UNSETTLED item (CF-002 None at index 0.80 after R2) settled by Cowork probe: [None, None, None, None] at 0.10, 0.30, 0.75, 0.80 (`recheck/scratch/T-AUD-587_coldread.md`).

### Correction history ###
- 2026-12-12 correction 1 (hand-back B43): R2 broke `test_t_aud_203_decel_co_not_cat.py` ("CF-002", 0.801), which
  pins CF-002 inside the C2 boost. Added R7 (drop the entry; CF-002 None at every index on that observation), the
  Files to touch line, the criterion 2 file, and a Resume bullet for the archived patch. Lost: keep CF-002 in C2
  (blocks the masking fix).

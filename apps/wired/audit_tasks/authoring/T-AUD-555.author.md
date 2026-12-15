# T-AUD-555 — authoring sidecar (Windows Cowork, 2026-12-11)

Input: RULINGS.csv W1438 (CONTRADICTED, T-AUD-531) and the ledger row T-AUD-533, split strictly: the wiki sentences
stay in 533 (Cowork inline), the gate is this row. Tier 3 (guard logic), Plan REQUIRED, Opus 5.5 medium headless.

### Verified context ###
1. P0-P2 at base `1b3d0de1` (`grep -rn "sum_valid_max\|sum_external_o2_max\|external_o2_suspect"` in `labs/gaslab`).
2. Readers: `rule_engine._calibrate_o2_bias_low_bounds` reads `sum_valid_min/max` for the wideband copy;
   `_is_external_o2_suspect_leak` hard-codes 16.0-18.0 (P1); `_is_low_triangle_exhaust_air_leak` hard-codes 14.0.
3. Rehearsal (`C:/4DApp/recheck/scratch/preauthor_20261211/rehearse.sh`, 553 patch applied, P0 -> 17.5 only,
   reverted, tree clean after): P3, failing `test_validity_gates_match_wiki`, `test_wiki_drift_thresholds_match_vocab`,
   `test_wideband_o2_bias_low_co2_window_follows_triangle`.

### Rulings and the tradeoff that lost ###
- Plan-gated, not a pre-ruled number. Lost: Cowork picking 17.5 now; the sum at leaner λ and the leak rule's key need
  the computation the plan does, and the gate is guard logic.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | P0 alone on the 553 patch: P3 (Verified context 3); the plan resolves the three |
| step 2 | DEFERRED | `passed`, no `failed` |
| step 3 | DEFERRED | `passed`, no `failed` |
| step 4 | DEFERRED | counts block |
| step 5 | DEFERRED | per-case lines, then `compared 314` |
| step 6 | DEFERRED | four `CLAIMS OK` |
| step 7 | DEFERRED | `OK facts` |
| step 8 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits gaslab code, ontology, vocab, tests and both gaslab registers. Runs alone among gaslab rows, after 553 and 533.

### Progress hook ###
T-AUD-555: triangle VALID max + external-O2 leak band redesigned (W1438); plan-gated; registers re-keyed.

### Cold read ###
Not run: Plan REQUIRED (the cold read runs only on a `Plan: NONE` row).

### Correction history ###
(none)

- 2026-12-12 plan correction 1 (`corrections/T-AUD-555_plan_correction_1.md`): option A; leak decision C2 replaces Decision 2 after Codex REDESIGN; Files to touch + validity_gates.py and two collision test files (B40).

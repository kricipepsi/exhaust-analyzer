# T-AUD-583 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: variant G of T-AUD-572 (`C:/4DApp/recheck/T-AUD-572/variants572.out`, accepted 2026-12-12). Tier 3 (guard
logic): Opus 5.5 medium headless; T-AUD-572 is its survey; Plan NONE (one guard of two lines, measured as G); Codex
reviews the result.

### Verified context ###
1. P0 text has 2 matches: `grep -n 'if rule.rule_id in \["EL-001", "EL-003", "LC-001", "LC-002"\]:' labs/comlab/registry/integration_shim.py`
   -> 1000 (C3 block, 8 spaces) and 1038 (C4 PERSIST_BIAS branch, 12 spaces), at BASE 5f5cefb2.
2. `_has_own_strong_evidence` exists at integration_shim.py:959 (T-AUD-568).
3. Probe at 5f5cefb2: `_control_plausibility_state({hc 200, o2 1.5, dlc_signal_ground_drop_v 0.25})` ->
   CONTROL_REFERENCE_FAULT; `_score_rule(MF-001)` 0.951 (a), with P0300 1.0 (b), without the ground drop 0.951 (c).
4. G pruned MF-001/CF-001 before `_score_rule` under the same C3 state: FAIL->PASS 6, PASS->FAIL 0 of 290. R1 places
   the guard inside the C3 block, which is the first block of `_score_rule`, so the effect is the same.
5. Corpus: 314 cases, 290 not accuracy_excluded (`v7/load_corpus.py::DEFAULT_CSV_PATH`, counted 2026-12-12).

### Rulings and the tradeoff that lost ###
- Guard inside the C3 block, beside the SF and leak/lean prunes. Lost: a C3 clause in the 568 C6 guard (C6 needs no
  C5/C4 decisive; C3 runs first and must not depend on that).
- No EXP-N005 data edit (T-AUD-572). Lost: D+G (7 cases), because 0.25 V would be an invented reading.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `passed`, no `failed` (base comlab plus R2 tests) |
| step 2 | DEFERRED | `passed`, no `failed` (base `212 passed`) |
| step 3 | DEFERRED | counts block |
| step 4 | SIMULATED | T-AUD-572 G: the six P1 cases only |
| step 5 | DEFERRED | four `CLAIMS OK` after R4 |
| step 6 | DEFERRED | `OK facts` after R4 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits `integration_shim.py`, the comlab-code register and the facts files. Parallel with the Cowork relabel rows
T-AUD-578..582 (they edit `cases_petrol_v7.csv`, the yardstick and PROGRESS.md only). Not parallel with another shim
row or a FACTS.csv row.

### Progress hook ###
T-AUD-583: C3 reference fault -> MF-001/CF-001 need own DEFINITIVE or DTC row; 6 cases expected FAIL->PASS.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###

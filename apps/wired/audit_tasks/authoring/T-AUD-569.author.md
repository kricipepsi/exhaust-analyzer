# T-AUD-569 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: proposal P2 of `surveys/T-AUD-561_open_routes.md` (accepted 2026-12-12). Split strictly: P1 is T-AUD-568, the
data proposals are T-AUD-570..573. Tier 2: a field mirrored along an existing path plus two copied rule rows; no new
construction. Runs on Opus 5.5 medium headless while agy is out.

### Verified context ###
1. OBDLab already emits bank 2: `grep -n 'shrtft2: float | None' labs/obdlab/obdlab/schemas/payload.py` -> line 60 (P3);
   `sensor_signal_translator.py:241-242` sets them when `number_of_banks == 2`.
2. `composition.py::_run_obdlab` mirrors only bank 1 (`grep -n 'longft1=obd_payload.longft1,'` -> 588, P0).
3. `_PID_DISPATCH` has no `longft2`/`shrtft2` (`grep -n longft2 labs/comlab/registry/integration_shim.py` -> none);
   P1 at 349, P2 at 386.
4. `_trims_blocked(obd)` is True when `trim_analytics_gate` is present and not `VALID` (integration_shim.py:427-432).
5. `test_lean_condition_rules.py::test_t_aud_342_fix_values` pins one row per (rule, pid) for bank 1 only; it does not
   pin the list length, so R2 should not break it (R6 covers a pin found elsewhere).
6. The v7 loader reads `shrtft2`/`longft2` when `number_of_banks == 2` (`apps/wired/v7/load_corpus.py:161, 291`).
7. Survey V4 (run-time patch of the observation and of LC-001): FAIL->PASS 1 (case_008), PASS->FAIL 0 (P4).

### Rulings and the tradeoff that lost ###
- Bank 2 live only, gated like bank 1. Lost: a freeze-frame fallback; `FreezeFrameRecord` has no bank-2 trim.
- Threshold 10 % as bank 1 (S030 onset, T-AUD-342). Lost: a separate bank-2 edge; no source gives one.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `passed`, no `failed` (base comlab `1057 passed, 5 skipped` in T-AUD-553, plus R3 tests) |
| step 2 | DEFERRED | `passed`, no `failed` (base `212 passed`) |
| step 3 | DEFERRED | counts block |
| step 4 | SIMULATED | survey V4 (`C:/4DApp/recheck/T-AUD-561/variants.py`): case_008 only (P4) |
| step 5 | DEFERRED | four `CLAIMS OK` after R5 |
| step 6 | DEFERRED | `OK facts` after R5 |
| step 7 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Edits wired composition, COMLab schema, shim and one rule file, the comlab-code and rest-code registers and the facts
files. Runs alone among rows that write FACTS.csv (all gaslab rows, all wiki rows).

### Progress hook ###
T-AUD-569: bank-2 trims to registry; LC-001 longft2/shrtft2 ge 10 SUGGESTIVE; case_008 expected FAIL->PASS.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

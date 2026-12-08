# T-AUD-266 — authoring sidecar (Windows Cowork, 2026-12-08)

Input: ledger row T-AUD-266, ruled in `reviews/RULING_T-AUD-265.md` (Decision). Tier 3, Plan NONE: the rulings fix
every choice; second model on the result.

### Verified context ###
1. The C9 gate requires `warmup_cycles is not None and warmup_cycles >= 5 and miles is not None and miles >= 200.0`
   (`integration_shim.py::_health_confirmation_state`; read 2026-12-08 on 521d3819).
2. `readiness_supported_complete_bool` reaches the gate through `ui_payload.build_diagnose_payload` →
   `composition.py::_run_obdlab` → `ingestion.py::OBDLiveDataPayload` → `_PID_DISPATCH` (grep on 521d3819: one hit
   in each file). R3 copies this path.
3. C9's only consumer is `_score_rule` (NF-001/NF-002 boost); the C9 state is not shown in the UI, so the visible
   note is the L2 caption at the input.
4. **P1** MEASURED 2026-12-08 on 521d3819: `apps/ui` 131 passed. **P2** `apps/wired` 198 passed. **P3**
   `labs/comlab` 965 passed, 5 skipped (`cd apps/ui && $PY -m pytest -q | tail -1`, and the same for the others).

### Rulings and the tradeoff that lost ###
- Explicit checkbox. Lost: treating an empty field as "not supported" (fail-open on an unread value).
- Entered counters win over the flag. Lost: the flag wins (a user could tick it and hide a fresh clear).
- One flag for both PIDs. Lost: one flag per PID; RULING_T-AUD-265 finds them defined and mandated together.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `<n> passed` on the three new files |
| step 2 | RAN | before: `131 passed` (P1) |
| step 3 | RAN | before: `198 passed` (P2) |
| step 4 | RAN | before: `965 passed, 5 skipped` (P3) |
| step 5 | DEFERRED | `All checks passed!` on the edited files |

### Exclusivity ###
Runs alone on `fix/T-AUD-266`; no other row is queued.

### Progress hook ###
T-AUD-266: "PIDs $30/$31 not supported" checkbox lets C9 confirm on readiness alone; empty counters still abstain.

### Cold read ###
cold read 2026-12-08: skipped, no trigger (a new row, not patched; contradiction grep run by authoring-checks).

### Correction history ###
- 2026-12-08 correction 1 (Cowork inline, after the Codex result review APPROVE WITH CORRECTIONS,
  `C:/4DApp/recheck/codex/T-AUD-266_review.md`): 1 Medium and 1 Low upheld, both tests:
  `test_flag_with_one_counter_abstains` (kills M4, the skip when either counter is empty) and
  `test_flag_alone_is_no_c9_data` (kills M5, the flag counted as C9 data). Each mutant gives `1 failed, 6 passed`.
  Not upheld: 1 Medium (a ticked box with no other OBD value is not sent). The gate returns None for the flag alone,
  so the output is the same. After: shim 7 passed; COMLab 972 passed, 5 skipped.

# T-AUD-259 — authoring sidecar (Windows Cowork, 2026-12-08)

Input: ledger row T-AUD-259, ruled in `reviews/RULING_T-AUD-256.md` (answer A F010: PID $01 per-monitor supported and
ready bits; F011: misfire and fuel bits always complete on spark ignition). Tier 2: one form block, one function.

### Verified context ###
1. `readiness_supported_complete_bool` appears in apps/ui at app.py (3 lines: module default, the C9 select, the
   widgets dict), ui_payload.py (FIELD_HELP entry, the advanced-booleans loop) and tests/test_ui.py (widget line,
   `is False` assertion, the advanced key set) — `grep -rn readiness_supported_complete_bool --include=*.py apps/ui`,
   2026-12-08. The wired reader is `composition.py` (`obd_inputs.get(...)`), the C9 reader
   `integration_shim.py::_health_confirmation_state` (`readiness in (True, 1.0)`).
2. **P1** MEASURED 2026-12-08 on 4831dcff: `apps/ui` 104 passed; **P4** `apps/wired` 195 passed.
3. The FIELD_HELP dict starts below the `# T-AUD-261 (RULING_T-AUD-256` comment, so constants placed above it exist
   before `FIELD_HELP["readiness_monitor"]` uses `READINESS_STATES`.

### Rulings and the tradeoff that lost ###
- One four-state select per monitor. Lost: 14 checkboxes (supported + complete), which can encode "not supported
  but complete".
- Fail-closed derivation: True only when all seven are read. Lost: True when every read monitor is complete, which
  lets an unread monitor confirm health.
- The monitor keys stay in the UI. Lost: sending them to the labs, where no reader exists (no-dead-inputs rule).

### Gate rehearsal ###
Rehearsed 2026-12-08 in the working tree (patch `C:/4DApp/recheck/T-AUD-259/rehearsal.patch`, 220 lines), then
restored with `git checkout -- apps/ui` and the new test removed; UI back to 104 passed.
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | `12 passed in 1.53s` (P2) |
| step 2 | RAN / SIMULATED | before `104 passed` (P1); after `116 passed in 9.49s` (P3) |
| step 3 | RAN / SIMULATED | `195 passed in 9.14s` (P4) before and after |
| step 4 | SIMULATED | `All checks passed!` |
| criterion 5 | SIMULATED | `"—" in states or ` removed: `2 failed, 10 passed in 1.43s` |

### Exclusivity ###
Runs alone on `fix/T-AUD-259`; T-AUD-260 follows and touches app.py's basic-mode block.

### Progress hook ###
T-AUD-259: 7 per-monitor readiness selects replace the one C9 bool; bool derived fail-closed.

### Cold read ###
cold read 2026-12-08: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
- 2026-12-08 correction 1 (Cowork inline, after Codex gpt-6.2-sol review APPROVE WITH CORRECTIONS,
  `C:/4DApp/recheck/codex/T-AUD-259_review.md`): Low upheld — no test showed that app.py forwards the selects to the
  payload. Added `test_app_forwards_a_selection_to_the_payload` (AppTest, `validate_widgets` stubbed): it fails with
  `**adv_readiness` dropped (`1 failed, 12 passed`). After: 13 passed; UI 117 passed; ruff clean.

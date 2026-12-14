# T-AUD-828 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-828 (triage S2, T-AUD-672 D15). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-672/D15 on cc2c8a13: `REPRO D15 fault_code=LC-001(lean_condition) vs NS-NO-RULE(non_starter) when routing_directive is a dict`.
2. Baselines on cc2c8a13: registry `728 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- Follow the in-module pattern.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `728 passed, 5 skipped` |
| step 3 | DEFERRED | restore only |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
integration_shim.py. After T-AUD-827; last of the shim chain.

### Progress hook ###
T-AUD-828: _non_starter_gate reads dict or object; D15 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

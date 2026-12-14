# T-AUD-815 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-815 (triage S2, T-AUD-776 D1 (twin D2)). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-776/D1 on cc2c8a13: `REPRO D1 P0507->NF-001 0.93, P0305->NF-001 0.93 (active_mil=True)`.
2. Probe T-AUD-776/D2 on cc2c8a13: `REPRO D2 P0171+P0301+P0420 -> NF-002 no_fault 0.96`.
3. NF-001 DTC row: 19 codes, `none_present`, GATING. NF-002: `[P0171]`, `any_match`, GATING.
4. `schema_v2.py` `strategy: Literal["any_match", "all_match", "none_present"]`.
5. Baselines on cc2c8a13: registry `728 passed, 5 skipped`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- A new strategy. Lost: grow the 19-code list (never complete; the triage names the DSL gap).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: REPRO |
| step 3 | RAN | base on cc2c8a13: `728 passed, 5 skipped` |
| step 4 | DEFERRED | restore only |
| step 5 | RAN | base on cc2c8a13: `282 passed` |
| step 6 | DEFERRED | clean for this row's files |

### Exclusivity ###
schema_v2.py, integration_shim.py, no_fault.json. Before T-AUD-816 and T-AUD-826..828.

### Progress hook ###
T-AUD-815: only_codes strategy; NF-001/NF-002 gate on the confirmed set; 776 D1, D2 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

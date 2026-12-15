# T-AUD-816 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-816 (triage S2, T-AUD-776 D3). Tier 1: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-776/D3 on cc2c8a13: `REPRO D3 ECT 120 degC, MIL only -> NF-001 0.93`.
2. NF-001 `obd_evidence` has no `ect_c` row.
3. Baselines on cc2c8a13: registry `728 passed, 5 skipped`.

### Rulings and the tradeoff that lost ###
- 120 °C from OBD_VOCABULARY §23.1. Lost: 108 °C (OV-001's warning band; would block no-fault on warm hot days).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `728 passed, 5 skipped` |
| step 3 | DEFERRED | restore only |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
no_fault.json. After T-AUD-815.

### Progress hook ###
T-AUD-816: NF-001 ect_c lt 120 GATING; D3 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

# T-AUD-818 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-818 (triage S2, T-AUD-780 D5 (twin T-AUD-677 D1)). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-780/D5 on cc2c8a13: `REPRO D5 DNA / VIN unticked: no 'Primary symptom (Tier 1)' widget`.
2. Probe T-AUD-677/D1 on cc2c8a13: `REPRO D1 raw_inputs has no 'triage' for a selected symptom with dna_module=False`.
3. Both probes REPRO on cc2c8a13.
4. Baselines on cc2c8a13: ui `144 passed`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- One row for render and payload (one rule, CHARTER B1).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: REPRO |
| step 3 | RAN | base on cc2c8a13: `144 passed` |
| step 4 | RAN | base on cc2c8a13: `282 passed` |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
apps/ui/app.py, ui_payload.py. Before T-AUD-819.

### Progress hook ###
T-AUD-818: symptom inputs and triage kept without DNA; 780 D5, 677 D1 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

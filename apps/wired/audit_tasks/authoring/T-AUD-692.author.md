# T-AUD-692 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-692 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. Probe F-C3-8 on 5e307a5b: 0.5/0.69 -> 0.7 NO_FAULT; 1.31/1.6 -> 1.3 NO_FAULT.
2. Probe F-C3-16: 18 inHg -> 60.9 kPa (P0).
3. Gauge vacuum = baro − absolute (definition); 1 inHg = 3.38639 kPa.

### Rulings and the tradeoff that lost ###
- Raise on out-of-range λ. Lost: a new failure flag in the payload; no consumer reads one.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | base `568 passed` on 5e307a5b (2026-12-13) |
| step 4 | RAN | base `212 passed` on 5e307a5b (2026-12-13) |
| step 5 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits OBDLab o2_normalizer.py and pid_ingestion_validator.py. Runs after T-AUD-689 (o2_normalizer.py).

### Progress hook ###
T-AUD-692: λ out of clamp raises; inHg gauge -> baro minus vacuum (18 -> 40.4 kPa); probes F-C3-8/16 flip.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 01 (2026-12-14, Cowork review): R1b added. R1 raise escaped diagnose() for wideband 0.65/1.35 (measured; base returns a verdict); route it to the OBD_INPUT_OUT_OF_RANGE abort in composition.py; +composition.py, +test_t_aud_692_wideband_abort.py in Files to touch. Lost alternative: keep the base clamp (rejected: F-C3-8 asks for a flag, not a silent clamp).

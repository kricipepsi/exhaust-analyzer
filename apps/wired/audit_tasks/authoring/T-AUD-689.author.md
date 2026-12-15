# T-AUD-689 — authoring sidecar (Windows Cowork, 2026-12-13)

Input: ledger row T-AUD-689 (triage T-AUD-685..688 of `repo/audit/FINDINGS_BASELINE_20261213.md`). Pre-authored for the
overnight loop (operator 2026-12-13: "prepare tasks for overnight loop - pre-author 20 tasks"). Tier 2; runs on Opus
5.5 medium headless (Hydrogen lane out of quota). Code rows get a second review (Codex or lane).

### Verified context ###
1. `grep -n 'throttle_pos' analytics_preconditions.py` -> Gate 6 reads `throttle_pos` (P0).
2. P1 = 70 in the gate, P2 = 75 in the thermal gate (2026-12-13).
3. `routing_tag_map.yaml` O2_HISTORY patterns P013x, P014[0-7], P015x, P016[0-7] (P3); OBDLab set P0130-P0161.
4. Probes F-C3-4/7/18 reproduce on 5e307a5b (FINDINGS_BASELINE_20261213).

### Rulings and the tradeoff that lost ###
- 75 °C for both. Lost: 70 for both; lowering the thermal gate moves every bucket of the corpus, raising the trim gate moves only the 70-75 band.
- O2 set = SAE J2012 / DTCLab. Lost: keep OBDLab's range; P0148/P0149 are not O2 codes.
- Registers and facts are resynced by Cowork after acceptance. Lost: the row resyncs them itself (T-AUD-569 pattern);
  that serialises every row on FACTS.csv and blocks parallel runs.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 2 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 3 | RAN | on base 5e307a5b: the probe reproduces the finding (it is the row's pass line; the after-state is the criterion) |
| step 4 | RAN | base `568 passed` on 5e307a5b (2026-12-13) |
| step 5 | RAN | base `594 passed` on 5e307a5b (2026-12-13) |
| step 6 | DEFERRED | clean for this row's files |

### Exclusivity ###
Edits OBDLab analytics_preconditions.py and o2_normalizer.py. T-AUD-692 (o2_normalizer.py) and T-AUD-706 run after it.

### Progress hook ###
T-AUD-689: gate reads throttle_pos_pct; warm 75 both gates; O2 set P0130-47/P0150-67; 3 probes flip.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
- 2026-12-13 (Cowork, hand-back SCOPE hard): three existing OBDLab tests/fixtures pin the old behaviour R4 says to update in place, but were missing from Files to touch. Added test_analytics_preconditions.py, test_o2_normalizer.py and pid_logset/logset.json. Ruling: CONFIRMED, authoring defect (the generator listed no pinning tests).

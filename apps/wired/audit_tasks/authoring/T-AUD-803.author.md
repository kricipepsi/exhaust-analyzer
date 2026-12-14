# T-AUD-803 — authoring sidecar (Windows Cowork, 2026-12-14, pre-authored for the overnight run)

Input: ledger row T-AUD-803 (triage S1, T-AUD-673 D1). Tier 2: agy lane, Neon medium. Plan NONE.
Code row: second review by Codex gpt-6.2-sol medium.

### Verified context ###
1. Probe T-AUD-673/D1 on cc2c8a13: `REPRO D1 near_normal=VVT_FAILURE era3_014=VVT_FAILURE diagnose=CT-002/cam_timing(0.80,abstained=False)`.
2. Rehearsal (scratch worktree of cc2c8a13, R1 line only, PYTHONPATH to the worktree): probe `NOREPRO D1`; gaslab `2 failed, 343 passed, 1 skipped, 4 deselected`, the failures `test_rank_candidates.py::test_returns_all_matching_candidates` and `test_rule_engine_reachability.py::test_all_chemical_signature_values_reachable`; wired `282 passed`.
3. Survey `C:/4DApp/recheck/scratch/survey_T-AUD-803.md`: POA_SIGNATURE PINs (rows 4-6) and MW-008 INCOMPLETE_OXIDATION keep their verdicts, because those catch-alls still match.
4. `rule_engine.py::_matching_fault_candidates` skips `requires_dtc` entries (T-AUD-506).
5. Baselines on cc2c8a13: gaslab `345 passed, 1 skipped, 4 deselected`; wired `282 passed`.

### Rulings and the tradeoff that lost ###
- VVT_FAILURE gated on a DTC, the EGR_DILUTION_MISFIRE precedent; wiki 06b:79 gives the P001x DTC to DTCLab. Lost: 'no catch-all wins alone' (breaks the POA_SIGNATURE and MW-008 verdicts, and wiki 10 names a CATCH_ALL winner class with ceiling 0.55).
- Re-tiered 3 -> 2: one data line, no code path. Lost: plan gate (nothing to plan after the ruling).
- Wiki 06b:193 'SPECIFIC' is the wiki's error: the box cannot be specific when it spans the envelope.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base on cc2c8a13: REPRO |
| step 2 | RAN | base on cc2c8a13: `345 passed, 1 skipped, 4 deselected` |
| step 3 | RAN | base on cc2c8a13: `282 passed` |
| step 4 | DEFERRED | clean for this row's files |

### Exclusivity ###
Ontology, two GASLab tests, two GASLab wiki pages. Before T-AUD-805 (same suite, tie-breaks). Parallel-safe with the registry, router, shim and UI rows.

### Progress hook ###
T-AUD-803: VVT_FAILURE requires_dtc; near-normal idle -> UNCLASSIFIED; D1 NOREPRO.

### Cold read ###
skipped, plan-gated: no trigger fired (no contradiction grep hit, not a patched task).

### Correction history ###
(none)

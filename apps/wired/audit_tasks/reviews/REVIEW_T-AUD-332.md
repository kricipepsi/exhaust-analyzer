# REVIEW T-AUD-332 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** The six Catalyst_Masking corpus rows (all synthetic) are relabelled from
`catalyst_failure` to `mechanical_wear`, as T-AUD-330 ruled: each note says a working cat masks an engine fault.
Commit 7aac73db on audit-T-AUD-329 (stacked like T-AUD-328..331).

Rulings (`recheck/scratch/survey_T-AUD-332.md`, edit script `recheck/scratch/t332_edit.py`):
- Codes by the note's mechanism: oil burn or ring blow-by -> MW-001 (worn rings / oil consumption): CSV-122,
  EXP-N008, EXT-232, EXT-233. Unspecific "mechanical wear" -> MW-004 (general wear): CASE-015, CSV-121. The `ERR-`
  prefix stays on rows that had it; EXP-N008 is a SURFACE_DEFECT row and takes the short form `MW-001`.
- `catalyst_index_ratio` 0.801 / 0.831 / 0.809 -> 0.70 on CSV-121, EXT-232, EXT-233. The notes say the cat works and
  the mode 06 margins (-300.5, -315.5, -304.5) are in the same range as the passing rows CASE-015 (-255.0, index 0.71)
  and CSV-122 (-250.5, 0.701); the index was the outlier. Lost: relabel only, which leaves three rows that contradict
  themselves (C2 > 0.75 calls the cat failed on a working cat).
- Confidence bands and `expected_state` are unchanged. `source_category` stays `catalyst_failure`: it is the source's
  provenance and only a run filter.
- `test_oracle_repin.py` `FAMILY_BANDS` gains `mechanical_wear: (0.90, 1.00)`, EXP-N008's band unchanged. Lost:
  removing EXP-N008 from `SURFACE_DEFECT_IDS` (rewrites a historical set).
- New named yardstick `V3_YARDSTICK_2026-12-09-AUD332` (csv 88c4f245…, oracle subset b7bc7bb9…), as T-AUD-174 did for
  the T-COMA-3c relabel; `test_yardstick_rebind.py::test_active_v3_hash_lock_accepts_current_corpus` failed before it.

Measured (`recheck/scratch/t332_base.txt`, `t332_after.txt`; v7 run_suite, 314 cases):
- fault_family failures 82 -> 86, fault_code 168 -> 169, state 6 -> 7, accuracy 101/294 -> 100/294. This is the
  honest delta: four rows (CSV-121, EXP-N008, EXT-232, EXT-233) passed as catalyst_failure for the wrong reason.
  After: CASE-015 and EXT-232 -> NF-001, CSV-121, CSV-122 and EXT-233 -> LC-001, EXP-N008 -> CF-001 (with no
  index; CF-001 fires on `co2 >= 13`, the T-AUD-323 defect). mechanical_wear 0/10.
- Suites: apps/wired 256 passed; comlab registry+tests 980 passed, 5 skipped; apps/ui 138 passed. Tree clean.
- No code-claim register anchors the three touched files.

Second review: Codex gpt-6.2-sol, one embedded prompt with T-AUD-326 (`recheck/codex/T-AUD-326-332_review.md`): no
finding on this row.

Routing: registered tier 2, done inline as tier 1 (six rows of cell edits and a test-map entry; a dispatch cost more
than the work). Follow-up: the engine names no
catalyst-masking pattern (mechanical_wear 0/10); that is detection work, not this row.

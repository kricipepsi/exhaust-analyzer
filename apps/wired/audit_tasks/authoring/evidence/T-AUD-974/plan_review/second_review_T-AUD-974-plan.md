## Plan review: T-AUD-974 (plan plus Cowork correction 1)

I checked the plan against the repo at `ba7ed928`. The rule order, the masking co cap, the R2 rich arm with its HC gate, the R4 test edits and the four mutants are all sound. One defect is left. It comes from where correction 1 tells the implementer to put the S2 filter.

### Finding 1: the S2 filter placed as written misses the ranking path (wrong value)

**What the correction says.** The S2 filter goes "beside the other candidate filters". In `rule_engine.py`, the only candidate filters are in `classify()` Step 4: `_separate_o2_bias_high_by_trim` and `_separate_o2_bias_low_by_trim` (`gaslab/rule_engine.py:620-625`).

**Why that is not enough.** `gaslab/ranking.py:263-265` has its own copy of the candidate pipeline. It calls `_matching_fault_candidates`, then `_resolve_candidates`, then `_separate_o2_bias_high_by_trim`. It never calls `_separate_o2_bias_low_by_trim`. So a filter added only in `classify()` never reaches `rank_candidates()` or `classify_top3()`.

**The wrong output.** Take the plan's soft-finding-2 reading: hc 300, co 6.0, co2 6.0, o2 4.5, nox 30, λ 1.005. `classify()` drops `RICH_MISFIRE`. But `rank_candidates()` and `classify_top3()` still rank `RICH_MISFIRE` from the widened box. The same is true for R5(d), r4a and r4d, where it shows up as a lower-ranked entry. That is the "box disagrees with its own rule" defect that correction 1 calls binding, just on the second public path. Neither R5(f) nor the "drop the filter" mutant would catch it, because both use `classify()` only.

**Fix.**
- Apply the filter in one place that both paths share: inside `_matching_fault_candidates`, or at the start of `_resolve_candidates`. The alternative is to call it in `ranking.py:265` as well, the way T-AUD-832/983 mirrored the earlier filters.
- Add one R5(f) assertion that `RICH_MISFIRE` is absent from `rank_candidates(...)` for the same reading. The "drop the filter" mutant must turn that assertion red too.

### Checked, no finding
- **Masking cap.** No other module copies the masking rule or the collision rule. `ranking.py` reaches both through `_definitive_match`, so the cap and the HC-gated arm reach both paths.
- **lambda_chem.** It cannot crash in the filter: `RICH_MISFIRE` co min 0.5 keeps the carbon sum above zero, and `brettschneider.py:45-50` guards the zero case anyway.
- **No other route adds `RICH_MISFIRE`.** It appears in the ontology only at the grammar keys and its own entry, so no RPM route in `_resolve_candidates` can put it back after the filter.
- **EGR_DILUTION test flip** (`test_audits_filtering_edges.py:42-43`). It restates the new co == 0.5 overlap. It does not loosen the test, and the `requires_dtc` gate still keeps the fault out of bound matching.
- **c1f edit.** The assertion is unchanged and only the reading moves. At co exactly 0.5 the RICH box (closed at 0.5) still matches, and POA outranks it. That is the same rank dependence c1f had at co 1.0 on base, so it is not new.
- **Overlap faces with correction 1.** On the hc == 1000 face at λ ≥ 1.0, the S2 filter drops RICH, so IGNITION wins. On the o2 == 3.0 and nox == 50 faces, the cam rule or the HC arm decides. Each reading still gets one winner.
- **Engine state, catalyst and sensor type.** No-cat cars still need co > 1.5 to enter the collision rule (unchanged). The only WIDEBAND difference is the O2_SENSOR_BIASED_HIGH bounds, which do not touch (a)-(f). Validity is checked before the rules and is unchanged.

VERDICT: RETHINK

## Cowork ruling (2026-12-16)

Finding 1 re-derived (`ranking.py:263-265` calls `_matching_fault_candidates`, `_resolve_candidates`, `_separate_o2_bias_high_by_trim` only) and confirmed. Fix folded into `corrections/T-AUD-974_plan_correction_1.md` (filter in `_matching_fault_candidates`, rank assertion in case f). The missing low-bias separator in ranking.py is pre-existing: registered as T-AUD-991. Plan approved.

PROCEED

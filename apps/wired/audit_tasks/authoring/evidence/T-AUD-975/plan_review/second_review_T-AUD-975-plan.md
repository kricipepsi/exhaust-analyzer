**PLAN REVIEW — T-AUD-975 — 2026-12-16**

The plan meets the Goal and R1–R4. I re-ran its numbers and they match. I found no finding that would crash code or lose data. One wrong classification appears on real readings, but the plan disclosed it (A1) and Cowork has already moved it to T-AUD-971. The repo is unchanged: I worked in memory and on a temporary copy, which I deleted. As read-only reviewer I did not write a correction file or run the second-review lane.

**What I re-ran (9 checks, all match the plan)**
- **Pinned values:** P1, P2 and P4 match `gas_lab_ontology.yaml:267-276`, `:111-120` and `rule_engine.py:204-227`. The plan's lines 272, 273 and 276 are the co, co2 and lambda lines.
- **Separator placement:** `classify()` calls the high-side separator at `rule_engine.py:572`, then ranks at `:578`. The new call goes between them, so the ranking never sees both `RICH_MIXTURE` and `O2_SENSOR_BIASED_LOW` together.
- **The plan's readings:** with R1 and R2 applied in memory, every point gives the plan's result:
  - λ 0.82 on WB and NB: no trim, −15 and +5.0 give `RICH_MIXTURE`; +5.01 and +15 give `O2_SENSOR_BIASED_LOW`.
  - λ 0.85 and λ 0.90 on WB: only `RICH_MIXTURE` is a candidate (co2 is above the calibrated box's 11.0, or co is under 5.0), so (c) stays `RICH_MIXTURE`.
  - λ 0.85 and λ 0.90 on NB: trim decides, as the plan says.
- **Suite on the copy with R1+R2:** `4 failed, 421 passed, 1 skipped, 4 deselected`, the same four tests the plan names. After its four test edits: `425 passed`. Adding the 27 new tests (6+6+5+2+2+6) gives `452`, as the plan expects.
- **Collision audit:** `find_uncovered_overlaps` goes from 94 to 86 with no new pair. None of the 8 pairs that drop out is in the exact set `gate_exposed_t_aud_934` (`test_validators.py:201`), so the exact-match test holds without edits.
- **Mutant M2** (separator ignores the trim): `_candidate_rank` gives `O2_SENSOR_BIASED_LOW` 15.03 against `RICH_MIXTURE` 37.87, so the ranking picks the sensor fault. That fails the 8 no-trim and −15 points the plan names.
- **673 "dna dropped" mutant:** with `fuel_trim=15.0` added, it still fails on the copy.
- **Mutant M1** (revert R1): the old box (co ≤ 3.0, co2 ≥ 13.0) does not hold the NB readings at λ 0.82, 0.85 or 0.90, so their (c) cases fail.
- **Test edits:** none loosens an assertion. Each keeps its expected value and only moves the input into the regime R1 and R2 define.

**Credit:** the plan found that hc 150 is above the box's hc max of 100 (F1). It also states that `rank_candidates` takes no trim and checks that the 673 mutant is still killed. And it disclosed A1 instead of quietly picking one reading of the Goal.

**Findings**

| id | sev | defect | evidence |
|---|---|---|---|
| C1 | CONCERN (tracked, not blocking) | Without a trim, on NB DNA, a real rich reading at λ ≈ 0.88–0.92 with co2 above 13.0 is now classified `O2_SENSOR_BIASED_LOW` (before: `UNCLASSIFIED`). That is the "replace the sensor" error the Context calls costly. The cause: R1 raises co max from 3.0 to 7.6 while `RICH_MIXTURE` co2 max stays 13.0, so `RICH_MIXTURE` is not a candidate and the A1 rule keeps the sensor fault. | In-memory grid (NB, no trim, hc 80, o2 0.1): 18 points move from `UNCLASSIFIED` to `O2_SENSOR_BIASED_LOW`. Example: co 3.1 / co2 13.2 (λ 0.916, sum 16.4). It is the same class as the λ 0.93 case (co 2.55 / co2 13.63), which already went to `O2_SENSOR_BIASED_LOW` before this change. The T-AUD-971 row (commit `01bcd170`) widens `RICH_MIXTURE` co2 max to 14.6 and must add that case; all 18 points have co2 ≤ 14.1, so that fix covers them. Until T-AUD-971 lands, this wrong value is live. Before acceptance, the T-AUD-971 case should cover the whole band λ 0.88–0.95 / co2 13.0–14.1, not only λ 0.93. |

No BLOCKING finding.

VERDICT: PROCEED

PROCEED

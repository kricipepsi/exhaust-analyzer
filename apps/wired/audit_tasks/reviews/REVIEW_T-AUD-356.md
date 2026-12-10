# REVIEW T-AUD-356 (MW-007 O2-by-cylinder survey, read-only; Cowork 2026-12-10)

**Verdict: ACCEPT, score 2, t=1/1.** Opus 5.5 medium headless (session 51e23006). Survey
`surveys/T-AUD-356_mw007_o2_cylinders.md` (262 lines, Q1-Q6), committed by Cowork (the row made no commit; read-only).
Docs row: no second review.

## Facts re-derived
- Verification: step 1 prints six headings `## Q1`..`## Q6`; step 2 lists only the three created paths.
- S040 `sources/S040.md:235-239` ("21% divided by 6, or 3.5%") and `:262-263` ("should output about 4.0% O2") hold.
- `apps/wired/wired/composition.py:758` `"cylinder_count": 4,` and `:771` `"confidence": "NONE",` (fallback DNA);
  `lab_pipeline_aggregator.py:365-367` aborts on `VinConfidence.NONE` (`ERR-ABORT-004`). So the fallback `4` does not
  reach the rule; the P1 `or 4` (decoder `0`, one corpus case) does.
- `test_mechanical_wear_rules.py:255-265` pins `o2 lt 4.0 GATING`.
- CSV-120: `gas_o2` 3.5, `source_category` mechanical_wear, `expected_fault_family` misfire, `expected_fault_code`
  MF-001 (my authoring-time grep showed the source category, not the expected family; the survey is right).

## Ruled for the build
- Formula `o2 < 0.5 + 21/n`, written `(o2 - 0.5) x n < 21.0` (derived pid `o2_rise_x_cylinders`). Anchor S040 verbatim
  arithmetic; equal to today's 4.0 at n = 6, so the 259 six-cylinder cases do not move. Lost: `24/n` (scales the 0.5 %
  baseline, which S040 does not) and `21/n` alone (S066 is tier C, only a verdict-column paraphrase for 4 and 8).
- Unknown count abstains: a new optional decoded-count metadata field, `None` when the decoder gives 0 or confidence
  is `NONE`; the derived pid never reads the `or 4` field. Lost: fixed 4.0 for unknown (a silent default; costs no
  corpus case either way, so the honest option wins).
- A heuristic count is known (decoder confidence PARTIAL; the 19 three-cylinder `smart` cases). Lost: unknown for
  heuristic counts (would need a new VINLab flag; no case needs it today).
- Corpus effect by reading: three misfire cases' O2 leg flips true (era1_012, era1_020, era2_004), each with a P030x
  code, so MW-007's `none_present` leg keeps it from firing. The build's suite run settles it.

## Open, carried to the build
- The survey's OPEN on how v7 routes the 8 `YearOutOfScopeError` cases: none is a wear or misfire case.
- MW-007 `passes_cases` CSV-120 is oracle MF-001 (misfire): a pre-existing label tension, not in scope.

## Next (split strictly)
- T-AUD-407: carry the decoded cylinder count to the sanitized metadata as unknown-when-absent (SessionMetadata field,
  `_build_metadata`, aggregator), tests 6-7. Tier 2.
- T-AUD-408: derived pid `o2_rise_x_cylinders` + MW-007 edge re-key + register (CK0484, CK0488 and stale rows), tests
  1-5 and 8. Tier 3, after 407.

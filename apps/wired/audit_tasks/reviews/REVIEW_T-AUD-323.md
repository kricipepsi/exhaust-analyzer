# REVIEW T-AUD-323 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** CF-004 (cold / unlit catalyst) `co2 >= 13.0` -> `co2 in_range 13.5-14.5`
(operator decision on CK0358, S023 unlit converter; = wiki W0442). Survey `recheck/scratch/survey_T-AUD-323.md`;
the row's CT-008 part was split to T-AUD-337.

- Commits on audit-T-AUD-323 (from audit-T-AUD-334): c9a5db2d (rule; NEW `test_cf004_co2_unlit_converter_band`,
  1 failed / 24 passed on the base rule file; YAML-PDF_4G_01 leaves `test_tunable_reweight_recovered_cases` with a
  comment, as era3_007 did in T-COMA-28: catalyst reached its top 3 only through the old `co2 >= 13`, which fired on
  nearly every car) and 119414db (register: comlab-code resync from c5ce6cbf, 58 moved, 1 changed; CK0358 = lower
  edge 13.5, new CK1618/K3798 upper edge 14.5; CK0358 CONFIRMED in RULINGS; crosscheck MATCH W0442; facts OK).
- Measured: comlab 981 passed, 5 skipped; apps/wired 261 passed; apps/ui 138 passed; v7 corpus fault_family 86,
  fault_code 169 (unchanged; YAML-PDF_4G_01 already failed family, winner CT-002). CLAIMS OK in all four groups.
- Second review: Codex gpt-6.2-sol APPROVE (`recheck/codex/T-AUD-323-337_review.md`, one embedded prompt with
  T-AUD-337), each ruling cited, no finding.
- Routing: registered tier 3, done inline as tier 1 (a rule-value edit like T-AUD-324/325/328).

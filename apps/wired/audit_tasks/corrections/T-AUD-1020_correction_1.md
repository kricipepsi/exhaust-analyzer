# T-AUD-1020 correction 1 (Cowork, 2026-12-19)

Hand-back upheld (hard UNSATISFIABLE): Cowork spec defect. R1 by design makes a rule with no chemistry rows supported by
one satisfied non-GATING row, so `test_t_aud_776_d1_nf_only_codes.py::test_e_only_codes_is_not_positive_evidence`
(last assertion, line 78) no longer tests what it was written for (that an `only_codes` row is not a second
supporting row): its synthetic rule has no chemistry rows.

## C1 Authorised re-pin (adds `labs/comlab/registry/tests/test_t_aud_776_d1_nf_only_codes.py` to Files to touch)
Change only the last assertion of `test_e_only_codes_is_not_positive_evidence`: give the synthetic rule one GATING
chemistry row that NORMAL_OPERATION does not meet (any non-NORMAL_OPERATION state), keep the `hc <= 50` SUGGESTIVE OBD
row and the `only_codes` row, and assert `not _strict_support(...)` on NORMAL_OPERATION as before. The rule then stays
under the old two-row test, so the assertion again proves that `only_codes` is not a supporting row. Do it as its own
change and record it as a soft SCOPE finding. Change nothing else in that file.
Lost alternative: delete the assertion (loses the only_codes proof).

## C2 The plan gate still applies
After the readiness challenge, write `## Plan` (with the R2 per-rule reading), then stop with PLAN READY.

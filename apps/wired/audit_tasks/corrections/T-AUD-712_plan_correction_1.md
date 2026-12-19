# T-AUD-712 plan correction 1 (Cowork, 2026-12-19) — Plan: APPROVED

## C1 (hand-back finding, upheld): Verification step 2
Cowork spec defect. Option (B) is the outcome R2 forces (no repo source covers every family), and under (B)
`impacted_subsystems` stays `[]`, so `audit/recheck_20261213/probes_D2/F-D2-4.py` (via
`audit/scratch/D2/test_d2_probes.py:190`) still prints its `defect reproduces` line. The probe is Cowork's and stays
untouched. Step 2 after-state: record the probe line as it is; it no longer names the `engine` group or the
placeholder step. The decisive check is the NEW test (no placeholder triple on the production path). Cowork re-cuts
the probe after acceptance.
Lost alternative: authorise a probe edit (probes are Cowork's).

## Plan
Option (B) as planned, with its choices 1-5 (keep the NS-NO-RULE and OPTIMAL_HEALTH step texts; `FaultEnrichment`
defaults `None` / `[]`; leave `actionable_remediation`; UI guards inside the existing expander; re-pin
`test_route_populates_fault_enrichment` as its own change, recorded as a soft SCOPE finding).
Second-model plan review not run: the plan applies the spec's own option (B) mechanically; the result gets the
second-model review.

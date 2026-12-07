# T-AUD-118 — v1 rich-fault 0.95 ties (Windows Cowork ruling, 2026-12-06): closed without acceptance

- Measured: the v1 path runs only with `use_v2_registry=False`. Default `USE_V2_REGISTRY` = "1"
  (`labs/comlab/comlab/core/lab_pipeline_aggregator.py:125`); rg finds no non-test code that sets v1 (composition.py
  comments name v1 as having "no reader on the default v2 path", F-C4-5). The v7 corpus runs v2.
- Ruling: no tie-break code on a path nothing runs (engineering rule 3). The ties (ERR-RM-003/004/006/007 at 0.95,
  stable sort by registry order, `fault_atlas_router.py:1677`) stay recorded here and in `recheck/codex/T-AUD-77_review.md`.
  The real decision is whether v1 stays: new row T-AUD-142 (read-only survey of what v1 retirement touches). Lost:
  a specificity tie-break in v1 now (new guard logic, tier 3, no live consumer).
- Note: v1 registry value fixes (e.g. T-AUD-116, T-AUD-141 gates) are also not live on the default path; their KG text
  edits are (KG enrichment is shared).

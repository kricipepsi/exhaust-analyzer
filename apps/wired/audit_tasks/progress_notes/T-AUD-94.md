# T-AUD-94 — G12 ruling (Windows Cowork inline, 2026-12-06; HIGH_ASSURANCE posterior floor, P011, design value)

P011: wiki CW0375 HIGH_ASSURANCE posterior floor ≳ 0.80 (`labs/comlab/wiki/09_calibration_confidence.md:59`) vs the
v2 label threshold `clamped_score >= 0.70` (`labs/comlab/registry/integration_shim.py:1354`, default path) and v1
`MIN_CONFIDENCE_THRESHOLD = 0.70` (`labs/comlab/comlab/core/fault_atlas_router.py:78`).
- v2 label: choice `>= 0.80`, equal to ABSTAIN_FLOOR 0.80 (same wiki file, §CONCEPT_ABSTAIN). A fault verdict that
  survives abstention is then always HIGH_ASSURANCE, and a no-fault winner at 0.70-0.80 is labelled
  DEGRADED_ASSURANCE as the wiki says. Fix side: code. Lost: keep 0.70 (labels 0.70-0.80 HIGH while the same band
  abstains on faults).
- v1 `MIN_CONFIDENCE_THRESHOLD`: no change here. In v1 it is also the routing floor (scores below it route to
  no_fault, `fault_atlas_router.py:1717`), so moving it changes v1 routing; v1 is off the default path and its
  future is T-AUD-118. Lost: move both (changes v1 verdicts with no corpus on that path).
- Rehearsal: v2 label 0.80 -> registry 558/5, comlab 637, wired 193 unchanged. Fix row: T-AUD-132 (registered).

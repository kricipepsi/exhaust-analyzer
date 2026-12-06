# T-AUD-80 — G6 ruling (Windows Cowork inline, 2026-12-06; fix plan ruling: trip thresholds are ruled)

Bound already fetched: the UK MOT gas test passes "a lambda figure between 0.97 and 1.03" (`recheck/.firecrawl/aud66/q2.json:248`,
https://motoringchronicle.com/what-the-mot-emissions-test-actually-measures-and-how-to-pass-it/; a legal window).
The GASLab ontology uses the same edges: RICH_MIXTURE λ max 0.97, TIMING_RETARDED λ 0.97-1.03
(`labs/gaslab/gaslab/data/gas_lab_ontology.yaml`).
- P064 RM-001 "lambda < 0.97" (`labs/comlab/registry/rules/rich_mixture.json:8`) vs wiki W0411 "λ < 0.95"
  (`labs/gaslab/wiki/05_fault_atlas_part_a.md:44`). Choice: rich is λ < 0.97, the edge of the legal window and the
  real RICH_MIXTURE gate. Fix side: wiki. Lost: < 0.95 (leaves λ 0.95-0.97, which fails the MOT, unclassified).
- P065 ERR-EF-007 text "lambda < 0.98" (`labs/comlab/comlab/config/kg/ecu_fault.json:175`). Choice: "lambda < 0.97".
  Fix side: code. Lost: 0.98 (inside the legal pass window: calls a passing car truly rich).
- P086 ERR-LC-010 text "excess air (lambda > 1.02)" (`kg/lean_condition.json:197`) vs wiki W0466 "λ 1.05-1.15 (false
  lean)" (`05_fault_atlas_part_a.md:99`). The text is the headline of the TIMING_RETARDED state, whose gate is λ
  0.97-1.03, so "> 1.02" and "1.05-1.15" both describe readings the state mostly rejects. Choice: the text says
  "slight excess air (lambda up to about 1.03)". Fix side: code. Lost: 1.05-1.15 in the text (the state gate rejects
  every such reading).
- Found: the GASLab ontology TIMING_RETARDED (λ 0.97-1.03, O2 <= 0.5 %, GAS_WIKI §7.13) contradicts the atlas row
  W0466 (λ 1.05-1.15, O2 1.5-3.5 %). Which signature is real needs a source: new row T-AUD-121.
- The fix T-AUD-81 is three text edits (one wiki row, two kg texts), no gate: tier 1 inline.

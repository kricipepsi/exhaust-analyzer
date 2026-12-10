# REVIEW T-AUD-368 — Windows Cowork, 2026-12-10 (read-only survey)

**Verdict: ACCEPT (score 2).** `surveys/T-AUD-368_lean_ghost.md` answers Q1-Q4 with commands, outputs and path:line
quotes; three points OPEN with settling commands. Tree clean after (only the three created files, committed by Cowork).

Findings used: Q1 MF-001 wins ghost misfires on its SUGGESTIVE P0300 row (0.901; MF-004 clamped at 0.70). Q2 on the two
lean ghost cases NF-002 ("Clean combustion with false lean DTC", `no_fault.json:115`) wins at 0.96; LC-001 fires on
P0171 at 0.90; LC-002 pruned by its GATING LEAN_MIXTURE row. Q3 measured: (a1) LC-002 on P0171: net -19 (22 PASS ->
FAIL); (a2) NF-002 removed: EL-001 wins, still FAIL; (b) LC-006: 0 moved, still FAIL; (c) oracles -> no_fault/NF-002:
+2, nothing else moves.

**Ruling (Cowork, 2026-12-10): option (c).** The case library's own conclusion is "Ghost_Lean_DTC_False_Trigger / Gas
perfect; false lean DTC", the registry has a rule for exactly that (NF-002), and the wiki says "The engine certifies
health only when NF-001/NF-002 fires" (`labs/comlab/wiki/09_calibration_confidence.md:79`). The LC-002 oracle was fitted
to the pre-T-AUD-369 TIMING_RETARDED misclassification. Lost: (a1) (-19 cases); (b) (copies the unused ghost rule MF-004
and still loses); keeping LC-002. Build: row T-AUD-376 (the two oracles, oracle form NF-002 / insufficient_evidence /
0.90-1.00 as measured in Q3 c).
Not ruled here: the no_fault sentinel tension (wiki 06:111-112) and the ERR-MF-008 case / symptom-prior lifts (T-AUD-364).

# REVIEW T-AUD-315 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** Harmonization phase 5 frame: `facts.py` applies Cowork rulings from
`labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` (header `anchor,status,fix_value,dispute,row,note`) as the last step.

- A ruling names a member claim (`anchor`), not a fact id: fact ids renumber when a register changes. Lost
  alternative: key on `fact_id` (silently re-targets after a resync).
- Measured: with the header-only file, `facts.py check` prints the same counts as before (CONFIRMED 74,
  CONTRADICTED 98, DESIGN_PARAMETER 512, OPEN 1175, PARTLY 249). Fail paths, each run on a temporary RULINGS.csv:
  unknown anchor, CONTRADICTED with no fix_value, status outside the set, second ruling on one fact (F0004 via
  CK0005 and CK0244): each prints its FAIL line, exit 1. ruff clean.
- No live consumer of FACTS.csv or facts.py outside the T-AUD-313/314 records (grep of repo, ops, loop_tasks).

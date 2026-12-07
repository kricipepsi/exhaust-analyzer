# T-AUD-131 — OBDLab idle-RPM docs and wiki (inline, Cowork; tier 1, docs)

Branch `fix/T-AUD-131` from `fix/T-AUD-130`. Split strictly by lab (operator 2026-12-05): this row is OBDLab;
COMLab docs + `Vault/_vocabulary` → T-AUD-195; VINLab docs → T-AUD-196.

## Survey
Stale-band grep (2200 | 3500-4500 | 3000-4500 | 650-900 | ~4000 | per-Euro table) over `labs/obdlab/**/*.md`: live
docs are only `docs/OBD_VOCABULARY.md` and `wiki/OBDLab_KG_Wiki.md`; `graph/` (generated) and `research/` (sources,
proposals) are history and stay. DLD/HLD/LLD/BDD/ADR name no band. No cold/fast-idle state exists in either live
file (grep `fast idle|cold idle|1000-1200`: none), so decision 4 needs no OBDLab edit.

## Edits (values from `IDLE_RPM_SOLUTION.md`, sources CONFIRMED by T-AUD-126)
- `OBD_VOCABULARY.md` §3.1: high idle per vehicle (`idle_rpm_high`), band ± 10 %, else 2500-3000, < 2000 not high
  idle; sources 96/96/EC, MOT, AU in place of SAE J1667 / BAR / Virginia. §3.2: stress target chain (U.2 → R51 →
  3750, bounded 2800-5000) and new examples in place of the per-Euro table. §3.3: curb and high-idle rows. The BP
  recommendation paragraph becomes history; the MAF table row and the Virginia source line are marked.
- `OBDLab_KG_Wiki.md`: §1 stress idle (typically 3750), §6.1 enum comments, §7 table row, §8.1 table (STRESS_IDLE
  load corrected to 10-60 % = the YAML), §8.2 YAML sketch = the live rules (curb `idle_rpm_low` fallback, high-idle
  rule with floor), §8.3 pointer, §11 profile intro, timing table row, closing note.

## VERIFICATION GATE
- obdlab `564 passed, 2 skipped` (unchanged; docs only).
- Residual grep in the two files: only history mentions (`HIGH_IDLE_LOAD (2200-2600)` retired; Virginia source
  marked US; the sketch's `notes:` = the live YAML text).

## Time
phase | minutes
---|---
survey + edit + verify | 12

# REVIEW T-AUD-327 (Cowork; tier 3, Opus 5.5 medium headless)

**Verdict: ACCEPT, score 3, t=5/25.** The downstream O2 voltage is no longer a fixed gate (operator decision "no
fixed downstream high gate", `wikiaudit/DISPUTE_DECISIONS.md`). Shim C4 decides PERSIST_BIAS / PERSIST_LEAN on
the propane response alone and abstains when it was not measured; SF-006 loses `o2_downstream >= 0.6`. Upstream
SF-001/SF-002 are split to T-AUD-335.

Facts (Cowork re-ran every Verification step on `audit-T-AUD-327` after cf79ff68):
- step 1 comlab `980 passed, 5 skipped`; step 2 apps/wired `261 passed` (256 + 5 new); step 3 apps/ui `138 passed`;
  step 4 `5 passed`; step 5 `fault_family : 86 failures`, `fault_code : 169 failures` (P3, unchanged); steps 6 and
  7 print `0`. Tree clean.
- The new tests on the base shim: `4 failed, 1 passed` (the -15.0 edge case is a mutation guard, passes on both, as
  the note predicted).
- Diff matches R1-R4 line for line (cf79ff68: 6 files, all in Files to touch). Implementer commits cf79ff68,
  f4798457, 757d6ef9; no hand-back. Assumption worked past: SF-006 `source_wiki_refs` keeps `OBD_VOCABULARY §12.1`
  (R2 said nothing else changes); harmless, left.
- Second review: Codex gpt-6.2-sol APPROVE (`recheck/codex/T-AUD-327_review.md`; embedded prompt
  `recheck/codex/T-AUD-327_prompt.md`). The first call returned a bare `APPROVE` with no citation
  (`T-AUD-327_review.bare.md`); re-run with a per-ruling citation line, R1-R4 each cited as met.
- Register (Cowork, 20847f4a): comlab-code resync from f5ae4147, moved 85, gone 5. The tool paired the replaced
  block in order and put K0292 on the new comment line; re-paired by hand to `is_bias` (789) and `is_lean` (790).
  CK0260 (> 0.7 V) and CK0262 (<= 0.4 V) removed and retired; propane claims CK0261/CK0263 kept on the new lines;
  CK0657 (SF-006) retired. RULINGS rows CK0260/CK0657 and crosscheck rows removed. CLAIMS OK in all four groups
  (comlab 764/820); facts OK (2094).

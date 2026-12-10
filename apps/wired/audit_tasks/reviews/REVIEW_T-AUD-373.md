# REVIEW T-AUD-373 — Windows Cowork, 2026-12-10 (inline, tier 1, docs)

**Verdict: ACCEPT (score 1).** Cowork did the row inline (a dispatch costs more than the work).
- `labs/obdlab/docs/OBD_VOCABULARY.md` §17: heading 35 values, `UNCLASSIFIED` line, note sentence (T-AUD-373).
- `labs/comlab/docs/Vocabulary/SEMANTIC_CONTRACT.md`: four "34-value" mentions -> 35 (lines 89, 184, 526, 712).
- `labs/gaslab/tests/unit/test_contracts.py`: test names and docstrings say 35 (T-AUD-370 Codex F2).
- Registers: obdlab-docs (moved 78, changed 2, gone 0) and comlab-docs (changed 4, gone 0) applied; enum-size claims
  CD1192, CD1210, CD1276, CD1330 and CD1105 set 34 -> 35. CD1105 (comlab OBD_VOCABULARY §17 heading) was left stale by
  T-AUD-370, whose Verification did not run the labaudit register checks.
- Out of scope (recorded): `labs/semantic/vocabul/*` (stale snapshot, still says 32-value upstream; nothing reads it);
  gaslab `wiki/00_index.md:25` history sentence "34-value" (W0006) kept as written.

Facts (commits e839169f 2cf76597 on `audit-T-AUD-373`): gaslab 285 passed; obdlab 568 passed, 2 skipped; comlab 1002 passed, 5
skipped; labaudit register checks CLAIMS OK x7 (comlab/obdlab/gaslab/dtclab docs, comlab/obdlab/dtclab wiki); code
claims OK x4; OK facts. Docs row: no second review.

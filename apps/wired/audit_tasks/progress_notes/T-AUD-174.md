# T-AUD-174 — v7 yardstick hash lock stale (inline, Cowork, tier 1)

Branch `fix/T-AUD-174` from `fix/T-AUD-192`.

## Ruling: new named yardstick, not a re-pin
- Every earlier corpus change got its own name (C3B, C6B, C5B, C4B, C9B) and the ACTIVE constants point at the
  newest; a frozen name means one hash tuple. Re-pinning C9B would make results scored under that name ambiguous.
  Lost: re-pin C9B (one line fewer).
- `V3_YARDSTICK_2026-11-07-COMA3C` (date of the relabel 2a3b0d65, T-COMA-3c REAL-002): csv 82780e0b…, oracle subset
  fbd1e4cc… (both measured by `check_hash_lock(..., allow_new_yardstick='probe')` on the tip); scorer unchanged
  (dc47eb4f…). `V3_YARDSTICK_NAME`, `YARDSTICK_NAME`, `ACTIVE_CSV_SHA256`, `ACTIVE_ORACLE_SUBSET_SHA256` point at it;
  the C9B constants stay as history.

## VERIFICATION GATE
- v7 tests: 49 passed (before: test_yardstick_rebind 1 failed, 1 passed). The mutated-corpus refusal test still
  passes. wired 193; ruff clean.

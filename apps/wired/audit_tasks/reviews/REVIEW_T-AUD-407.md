# REVIEW T-AUD-407 (decoded cylinder count to COMLab metadata; inline, Cowork 2026-12-10)

**Verdict: ACCEPT, score 1 (inline), Codex second review APPROVE WITH CORRECTIONS (1 of 3 adopted).**
Commits `09bc2146`, then the correction on `audit-T-AUD-407`. Ruled tier 1: a copy of the reviewed T-AUD-393/395
displacement pattern (survey 356 Q5, tests 6-7). Lost: a tier-2 dispatch (costs more than the 11-line change).

## Change
- `SessionMetadata.cylinder_count_decoded: int | None` (2..12, default None).
- `_build_metadata` (wired): set only when confidence is not `NONE` and the count is an `int` in [2, 12].
  `cylinder_count` keeps its `or 4` for its other consumers.
- VehicleDNA path: `vin.cylinder_count`, or None on a `NONE`-confidence decode (Codex finding 2).
- Sanitized payload `metadata["cylinder_count_decoded"]`. No reader yet (T-AUD-408).

## Facts measured
- wired 209 passed (205 + 4 new); COMLab tests 403 (400 + 3 new) + registry 635 passed, 5 skipped (= baseline 1035
  + 3); ui 138; ruff clean; `git status` clean after restoring `case_library.html`.
- No routing change by construction: `git grep cylinder_count_decoded -- labs/comlab/registry` prints nothing.

## Codex findings (`reviews/CODEX_T-AUD-407.md`)
1. Out-of-range ints (1, 13) and non-numeric strings raise in `_build_metadata`: **not adopted**. The raise is at the
   existing `cylinder_count=int(... or 4)` / `Field(ge=2, le=12)`, unchanged by this row; it fails loud, not wrong.
   Every `cylinder_count` in the decoder's engine maps (`labs/vinlab/**/*.csv`) is in [2, 12]. My prompt's R2 said
   "outside [2, 12] is unknown"; that holds for the new field only. Classified too small (no reachable input).
2. VehicleDNA path with confidence `NONE` sent the count: **adopted** (the request aborts at ERR-ABORT-004 before
   routing anyway; the invariant now holds at the data). New test `test_none_confidence_vehicle_dna_count_is_unknown`.
3. Pydantic coerces `"6"` to 6 on direct metadata: **not adopted**: the same value, not a wrong one.

## Correction after acceptance (Cowork, same day)
The acceptance above ran no register check. Rehearsing T-AUD-408 found `check_code_claims.py` FAIL on groups comlab
and rest: the row's added lines moved claims in `ingestion.py` and `composition.py`. Repaired on this branch:
`resync_register.py --register comlab-code|rest-code --base 144e106c --apply` (moved 66 + 11, changed 0, gone 0).
Now four `CLAIMS OK` and `OK facts: 2087 facts`. An inline code row runs the claims and facts checks before accept.

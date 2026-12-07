# T-AUD-228 progress note (Cowork inline, tier 1, 2026-12-08)

## Readiness
(a) start state matches: branch fix/T-AUD-228 cut from fix/T-AUD-221 e2425b04, status clean, both doc lines count 1.
(b) step 1 before the edits: `SLICE FAIL open 7 of 7` (P1). Step 2: `GATES OK 19` (P3).
(c) P4 derived independently: `len(DTCRoutingTag)` = 17 (import of labs/dtclab/dtclab/schemas/vocabulary.py).
(d) no contradiction: COMLab_LLD.md:106 right column states "`DTCRoutingTag` has 17 values" (R3 holds).
(e) deliverable: two DTCLab doc lines 18 → 17, re-keyed, and seven claims ruled; check: SLICE OK 7 and GATES OK 19.

## Work
- R1: PRD_DTCLab.md:102 and HLD_DTCLab.md:156 18 → 17; resync dry run listed C0036 and C0134 CHANGED (moved 0,
  changed 2, gone 0), then `--apply`. TD0038, TD0140 value 17, note RESOLVED.
- R2: RD0019, RD0123, RD0124 (2026-06-16), RD0735 (2026-06-03): same_as cleared, RULED HISTORICAL.
- R3: CD0224: RULED QUOTED.
- Out of scope, named: HLD_DTCLab §5 "The 16 directly-pattern-matched tags" (not a registered claim).

## VERIFICATION GATE
step 1 `SLICE OK 7`; step 2 `GATES OK 19`; step 3 `0`.

## CODE REVIEW
Docs and register rows only; no code. CRLF kept (diff 11+/11-).

## Time
about 6 min.

# T-AUD-229 progress note (Cowork inline, tier 1, 2026-12-08)

## Readiness
(a) branch fix/T-AUD-229 cut from fix/T-AUD-228 a84bc7df; status clean; `4000 RPM` count 5 in each copy.
(b) step 1 before: `SLICE FAIL open 9 of 9` (P1); step 2 `GATES OK 19` (P3).
(c) OW0004 root value `~3750` read by slice_check; lines 547/554/558 name MAF-skew and timing test speeds.
(d) no contradiction.
(e) deliverable: LEAN-branch tree lines say stress idle (~3750 RPM) in both copies; 5 other claims unlinked.

## Work
- R1: both OBD_VOCABULARY.md copies, lines 706-707; resync comlab-docs and obdlab-docs (changed 2 each, moved 0,
  gone 0), applied. CD1147, CD1148, OD0878, OD0879 value ~3750, RESOLVED.
- R2: CD1095, OD0827 (MAF skew), CD1097 (timing reference), CD1101, OD0832 (timing check): same_as cleared, RULED NOT_SAME.

## VERIFICATION GATE
step 1 `SLICE OK 9`; step 2 `GATES OK 19`; step 3 `:3` in each file.

## CODE REVIEW
Docs and register rows only. Diff 17+/17-.

## Time
about 5 min.

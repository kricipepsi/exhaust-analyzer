# T-AUD-994 — authoring sidecar (Windows Cowork, 2026-12-19, overnight run 2)

Input: ledger row T-AUD-994 (from T-AUD-987). Tier 2 (996 precedent), lane gemini-4-neon-medium.

### Verified context ###
1. Probe `recheck/scratch/t1043/probe997.py` on 2e36fa86: idle-only (180/0.3/14.0/0.1/50), (240/0.35/14.2/0.2/60),
   (120/0.2/13.5/0.3/20): bound candidates include WORN_ENGINE and WORN_VALVE_SEALS; classify WORN_VALVE_SEALS by rank.
2. Rehearsal (R1 + R2 in export `recheck/scratch/t994`): all three -> WORN_ENGINE; gaslab 668 (generative excluded)
   with only `test_t_aud_987_frozen_ranking_scale.py::test_box_edit_does_not_flip_worn_pair` failing before R2 and
   passing after; wired 340 + 2 manifest tests that fail only in the export; v7 120/274 equal.
3. Call-site sweep: `_candidate_rank(name, faults)` (rule_engine.py:59) is the rank key the 987 pin now reads.
4. Idle-only rings leaf (130/0.25/14.5/0.15/40 -> WORN_PISTON_RINGS) is a separate pair, left out.

### Rulings and the tradeoff that lost ###
- Idle-only with WORN_ENGINE co-surviving: WORN_ENGINE (generic wear; the seal leaf needs its idle->2500 HC fall).
  Lost: the seal leaf by rank (972 box widening moved 240 grid readings, no evidence), and an evidence search (none
  gives an idle-only separator; GASWIKI-06A names the RPM differential).
- The 987 pin moves from classify to the rank order: its purpose (scale frozen against box edits) stays.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base `0` |
| step 2 | DEFERRED | NEW |
| step 3 | RAN | `668 passed, 1 skipped, 4 deselected` (2e36fa86) |
| step 4 | RAN | `120/274` base; rehearsal after equal |
| step 5 | DEFERRED | empty after the commits |

### Exclusivity ###
resolution.py, the 987 test and one NEW gaslab test.

### Progress hook ###
T-AUD-994: idle-only WORN_ENGINE/WORN_VALVE_SEALS -> WORN_ENGINE (seal leaf needs 2500 evidence).

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)

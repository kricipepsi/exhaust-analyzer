# T-AUD-374 — authoring sidecar (Windows Cowork, 2026-12-10)

Input: T-AUD-372 sidecar (the width tie-break stays; only the empty-candidate default invents a state). Tier 2, Opus
5.5 medium headless (agy out).

### Verified context ###
1. `rule_engine.py:476` `return ChemicalSignature.NORMAL_OPERATION, validity` under `if not candidates:` (step 5).
2. Probe 1: no v7 case has an empty candidate set (step-5 empty 0 of 314).
3. Rehearsal (R1 + R3 PIN edits on `audit-T-AUD-372`, then restored): gaslab `283 passed` + the validators pin
   (`35 == 34` before its edit; reachability passes with `DEFERRED_UNREACHABLE = set()`), comlab 1002 passed, 5 skipped,
   wired 200 passed; corpus vs `20261210_095200`: 0 of 314 differ.

### Rulings and the tradeoff that lost ###
- R1 UNCLASSIFIED for an empty candidate set. Lost: NORMAL_OPERATION (calls an unmatched reading healthy).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | 1 failed (validators `35 == 34`), 283 passed before the R3 count edit; the edit makes it pass |
| step 2 | SIMULATED | `1002 passed, 5 skipped` |
| step 3 | SIMULATED | `200 passed` |
| step 4, step 5 | SIMULATED | 0 of 314 differ |
| step 6, step 7 | DEFERRED | four `CLAIMS OK`; `OK facts` |
| step 8 | DEFERRED | empty |

### Exclusivity ###
Touches the gaslab code and docs registers: one register row at a time.

### Progress hook ###
T-AUD-374: GASLab empty candidate set -> UNCLASSIFIED (rule 8); reachability deferral removed; corpus 0.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).

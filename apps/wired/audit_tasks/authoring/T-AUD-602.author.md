# T-AUD-602 — authoring sidecar (Windows Cowork, 2026-12-12)

Input: operator DISPUTE (chat 2026-12-12) on the Mode $06 MID map. Evidence:
`repo/apps/wired/audit_tasks/results/T-AUD-602_obdmid_evidence.md` (Haiku extraction; Cowork re-read F1:1483-1491,
F1:670-672, F1:2494-2497, F3:3822-3824 and they match).

### Verified context ###
1. Consumers: the MID name is display only. `dtclab/core/mode06_evaluator.py::_lookup_component` copies it into
   `Mode06MonitorResult.target_component`; `apps/ui/app.py:671` shows it. No code branches on a name (grep of
   `target_component`, `Misfire Cylinder`, `EVAP Leak Test` in labs/comlab, apps/wired, apps/ui).
2. `tests/unit/test_mode06_evaluator.py` builds its own dictionary in `_make_dict(tmp_path)`; no test reads the real
   JSON, so a rename breaks no test. A NEW test must load the real file.
3. Register: 33 rest-code claims RK0120-RK0152 sit on JSON lines 3-35; all NON_DOMAIN except RK0128 (line 11, 0.040 in,
   condition "MID $31 EVAP small leak test") and RK0129 (line 12, 0.020 in). After the remap those two numbers live
   on lines 21 ($3B) and 22 ($3C): the claims must move lines. REHEARSED 2026-12-12 (scratch worktree): `resync_register.py --register rest-code`
   prints 24 CHANGED, 0 GONE; the claims stay on lines 11/12 and `check_code_claims.py --group rest` fails on RK0128/RK0129; swapping cand_id+line with RK0138/RK0139 leaves only the crosscheck line error, fixed in R4.
4. `MID_A1_TID_53` (`mode06_evaluator.py:30`, no-start aborted monitor) stays valid: $A1 is the general misfire MID.

### Draft rulings (Cowork decisions, 2026-12-12) ###
- Rename in place only: keep every key and the line count (no added or removed keys), so the register diff is
  CHANGED lines only. Lost alternative: add $41/$42/$45 heaters and $AA-$AD; that is new scope (no consumer asks).
- New names (library EVIDENCE unless marked):
  $05 "O2 Sensor Monitor B2S1" (Ford front HO2S table), $06 "O2 Sensor Monitor B2S2" (Ford rear HO2S table),
  $31 $32 $33 "EGR Monitor" (Ford DPFE/EGR rows), $34 "EGR Monitor" (structure only, J1979 knowledge),
  $35 "VVT Monitor Bank 1", $36 "VVT Monitor Bank 2" (Ford VCT), $37 "VVT Monitor Bank 3", $38 "VVT Monitor Bank 4"
  (structure only), $39 $3A "EVAP Monitor" ($39 ANSWER range only; $3A Ford phase 0), $3B "EVAP Leak Test 0.040\""
  (Ford P0442), $3C "EVAP Leak Test 0.020\"" (Ford P0456), $3D "EVAP Fresh Air / Purge Flow" (Ford blocked fresh air
  line), $A1 "Misfire General (all cylinders)" (Ford total engine misfire), $A2-$A9 "Misfire Cylinder 1".."8" (ANSWER
  T-AUD-256 a.md:43 + J1979 knowledge).
- Unchanged and sent to the OPEN research prompt: $01 $02 $21 $22 (confirmed, keep), $13 (not a J1979 MID in any
  source), $71 (secondary air: no library hit), $81 $82 (fuel system monitor in J1979 knowledge; library shows them
  only as TIDs), $E1 (manufacturer range).
- Re-rule F1033/F1034 (RULINGS.csv, Cowork's file) to CONTRADICTED with fix_value "$3B / $3C (Ford J1979 table)"
  at the review, editing the T-AUD-595 rows (one ruling per fact).
- Tier 2. Runs after T-AUD-601 (shared claims_rest.csv and facts files).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | `passed`, no `failed` (the NEW test fails on the base by design) |
| step 2 | DEFERRED | `passed`, no `failed` |
| step 3 | SIMULATED | scratch worktree `recheck/wt602` at `1c288d24`, R1 applied by script, resync `--apply`: 24 CHANGED 0 GONE; rest then `CLAIMS FAIL 2` (RK0128/RK0129 values not in lines 11/12); after the R4 swap only `crosscheck_dtclab.csv RK0129: line 12, claims line 22` (and RK0128) remain, which the R4 crosscheck edit fixes. Base: four `CLAIMS OK` lines (RAN) |
| step 4 | RAN | base: three `CLAIMS OK` lines (this row touches no lab register) |
| step 5 | DEFERRED | `OK facts` after R4; base `OK facts: 2079 facts ... OPEN 108, PARTLY 744` |
| step 6 | DEFERRED | nothing for this row's files |

### Exclusivity ###
Writes FACTS.csv / FACT_MEMBERS.csv and claims_rest.csv: no other row may run in parallel on those (T-AUD-603/604
wait). The T-LOOP-55..61 census rows touch none of these files.

### Progress hook ###
T-AUD-602: Mode $06 MID names to J1979 (EVAP $3B/$3C, misfire $A1 general); real-file test; rest-code re-key.

### Correction history ###
(none)

### Cold read ###
skipped, plan-gated (Plan: NONE, no trigger yet)

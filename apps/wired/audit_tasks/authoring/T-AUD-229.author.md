# T-AUD-229 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: split from T-AUD-228 (root OW0004). Surveyed on `fix/T-AUD-221` (1eb007b6). Tier 1: Hydrogen medium on the
lane, or Cowork inline.

### Verified context ###
1. OW0004 = `~3750` (`labs/obdlab/wiki/OBDLab_KG_Wiki.md:15`: "Stress Idle (StI): VIN-derived RPM (typically 3750
   RPM)"), RESOLVED by an earlier wiki edit (was ~4000).
2. Both OBD_VOCABULARY.md copies hold `4000 RPM` on lines 547 (MAF skew), 554 (timing table), 558 (timing rule), 706
   and 707 (LEAN-branch tree): `grep -c` → 5 each; the copies differ elsewhere (`cmp`: DIFFER).
3. **P1**: `slice_check.py <9 ids>` → `SLICE FAIL open 9 of 9`. **P3**: `gates.sh` → `GATES OK 19` (MEASURED).

### Rulings and the tradeoff that lost ###
- Lines 706/707 are the stress-idle point (the tree is the app's two-point protocol). Lost: unlink them too
  (the doc would keep a speed the app never asks for).
- MAF-skew and timing lines are other quantities. Lost: rewrite them to 3750 (no source says the skew or timing
  check speed is the stress-idle point).

### Gate rehearsal ###
Rehearsed on the local clone `C:/4DApp/recheck/sim-repo` (survey tip; the app tree was not touched) with
`C:/4DApp/recheck/preauthor-20261207/sim_229.py`.
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before; after `SLICE OK 9` |
| step 2 | RAN / SIMULATED | resync comlab-docs and obdlab-docs each `moved 0 changed 2 gone 0 claims re-keyed 2`; `GATES OK 19` |
| step 3 | RAN / SIMULATED | 5 and 5 before; 3 and 3 after |

### Exclusivity ###
Runs alone on `fix/T-AUD-229`, after T-AUD-228 (same CSV files, other rows).

### Progress hook ###
T-AUD-229: LEAN tree at stress idle ~3750 in both vocab copies (4 re-keyed); 5 speeds ruled NOT_SAME; SLICE OK 9.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

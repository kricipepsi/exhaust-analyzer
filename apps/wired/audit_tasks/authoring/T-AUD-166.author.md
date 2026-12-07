# T-AUD-166 — authoring sidecar (Windows Cowork, 2026-12-07, pre-authored for the overnight loop)

Input: ledger row T-AUD-166 (74 OBDLab docs suspects). Grouped by root on `fix/T-AUD-221` (1eb007b6): 8 already
RESOLVED (O2FailureMode count), OD0665 RESOLVED, OD0716-0718 wait on T-AUD-138; the rest split into T-AUD-166 (trim
encoding, 26), 231 (envelopes, 12), 232 (O2 voltage, 10), 233 (WOT + VE skew, 5), 234 (gas references, 10, triage).
List: `C:/4DApp/recheck/preauthor-20261207/slices.txt`. Tier 2 (26 claims, 5 files): Hydrogen medium on the lane.

### Verified context ###
1. Code: `labs/obdlab/obdlab/schemas/payload.py` trims `Field(ge=-100.0, le=99.22)`; `semantic_consistency_checker.py`
   `_TRIM_MIN = -100.0`, `_TRIM_MAX = 99.22`; `pid_ingestion_validator.py` cell LTFT `-100.0 … 99.22` (rg).
2. The COMLab copy `labs/comlab/docs/Vocabulary/OBD_VOCABULARY.md:36-38,149` already states the J1979 values (T-AUD-135,
   G18); R1's vocabulary literals copy it.
3. CW0079 register value `−200…+200`; its wiki line `labs/comlab/wiki/02_lab_input_contract.md:92` reads
   `−200…+198.4` (T-AUD-89 fixed the wiki, the register kept the old value).
4. `register.py` `NUM_RE = \d+(?:[.,]\d+)?` reads `100,99.22` as `100,99` + `22`: hence the space in R1's DLD:229.
5. **P1** `SLICE FAIL open 26 of 26`; **P3** `GATES OK 19`; P4 before `3 1 8 1 5` (MEASURED).

### Rulings and the tradeoff that lost ###
- Docs follow the code (fix side DOC; P001/G18 ruled J1979). Lost: none open; the wiki and code agree.
- ADR-0006 stays as written (Nygard: immutable). Lost: a superseding ADR-0007 (more text; the register note carries it).
- OD0654 RULED ROUND, not re-valued to 198.4: the exact J1979 sum is 198.44 (code `le=198.44`). Lost: edit the
  COMLab wiki to +198.44 (a wiki edit and a resync for a 0.04 % rounding).

### Gate rehearsal ###
Rehearsed on the local clone `C:/4DApp/recheck/sim-repo` (survey tip; the app tree was not touched) with
`C:/4DApp/recheck/preauthor-20261207/sim_166.py` (R1-R4 literal for literal).
| step | state | evidence |
|---|---|---|
| step 1 | RAN / SIMULATED | P1 before; after `SLICE OK 26` |
| step 2 | RAN / SIMULATED | resync `moved 0 changed 16 gone 0 claims re-keyed 25`; `GATES OK 19` (a first draft without the DLD space and without `±127` on line 149 gave `CLAIMS FAIL 2`: OD0463, OD0690) |
| step 3 | RAN / SIMULATED | `3 1 8 1 5` before; `0 0 0 0 2` after |

### Exclusivity ###
Runs alone on `fix/T-AUD-166`. T-AUD-231..234 edit other rows of `obdlab_docs_claims.csv`: run after this row.

### Progress hook ###
T-AUD-166: OBDLab docs trims ±127/±254 → J1979 (16 lines re-keyed); ADR-0006 ruled historical; SLICE OK 26.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###

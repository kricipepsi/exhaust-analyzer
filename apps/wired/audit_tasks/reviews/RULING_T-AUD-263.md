# Ruling T-AUD-263: C9 reset-age gate (warm-ups >= 5, miles >= 200)

Date: 2026-12-08 (Windows Cowork). Question: `C:/4DApp/external_research/RESEARCH_T-AUD-262_20261208.md` (RC01-RC03).
Answer: `C:/4DApp/external_research/answers/T-AUD-262_20261208.deep.md` (operator-run deep-research tool; the tool is
not named in the file). Claims were extracted by evidence-verifier (haiku) into
`C:/4DApp/recheck/scratch/T-AUD-263_claims.md`. Cowork checked by grep that each quote used below is in the answer
file. No quote is checked against its source page, because this session has no live web access.

Code under ruling: `labs/comlab/registry/integration_shim.py:837-840` (`_health_confirmation_state`). The gate returns
`SYSTEM_HEALTH_CONFIRMED` only when `warmup_cycles_since_clear >= 5` AND `miles_since_clear >= 200.0`, together
with full readiness, zero DTCs, a Mode $06 margin and trim checks. Otherwise it returns `SENSOR_HEALTH_UNPROVEN_ABSTAIN`.

## The answer

- The answer gives no per-claim verdict, no CSV block, and never uses the words "recently cleared".
- The values 5 warm-ups and 200 miles occur together in one place only: CARB Clean Truck Check, 13 CCR § 2196.3(c)(3)
  (answer line 3). Quote: "at least five (5) WUC since codes cleared (SCC), or at least 200 miles travelled SCC, or
  at least 400 minutes engine run time SCC, or at most two (2) incomplete OBD Monitors". The scope is heavy-duty
  vehicles of 14,000 lb GVWR and above. The counters are joined by **OR**.
- The CARB 2025 proposed text for 13 CCR § 1968.2 (answer line 10, quoted from an industry comment letter, adoption
  not confirmed) sets an on-board automatic readiness rule: ">= 15 warm-up cycles" AND "at least 200 miles have
  accumulated since the fault memory was last cleared". This is an ECU behaviour rule, not an inspection test.
- EPA's diesel I/M best practice (answer line 7, diesel vehicles at or below 14,000 lb, Cache County, Utah) uses
  > 500 miles AND > 30 warm-ups.
- The light-duty rules that apply are 40 CFR § 85.2222(c)(2) and BAR Smog Check (lines 4 and 6). They count incomplete
  readiness monitors by model year (MY 1996-2000: 2 or fewer unset; MY 2001+: "no more than one unset readiness
  monitor"). They have no distance or warm-up counter.
- Line 12: "Neither SAE J1979 / ISO 15031-5 nor BAR's light-duty Smog Check pass/fail standards establish a numeric
  'recently cleared' cutoff".

## Verdicts

| claim | verdict | reason |
|---|---|---|
| RC01 (>= 200 miles) | PARTLY | 200 miles is a CARB value for heavy-duty trucks (OR-joined) and a proposed ECU rule. No light-duty inspection rule uses it. |
| RC02 (>= 5 warm-ups) | PARTLY | 5 warm-ups exists only in the heavy-duty Clean Truck Check, OR-joined. |
| RC03 (US I/M flags "recently cleared" by counters) | CONTRADICTED for light-duty petrol | Federal I/M and BAR detect cleared codes through incomplete-monitor counts. Line 12: no numeric cutoff. |

The DISPUTE of 2026-12-08 is upheld. `V3_C9_REVEAL_CONTRACT` calls the gate "standardized (CARB)", but no standard
sets this gate for the cars this app covers (petrol passenger cars).

## Decision

**Keep the values 5 and 200 in the code. Correct the label.**
- Gain: the gate errs in the safe direction. A car below the counters gets "unproven" (abstain) and never a false
  "healthy". The code's AND is stricter than CARB's OR. The C9 gate also already requires every readiness monitor to
  be complete, which is stricter than the federal limit of at most one unset monitor.
- Cost: the numbers stay as a heuristic. A car that is really healthy can show "unproven" for its first 200 miles
  after a code clear.
- Lost alternatives: (a) drop the counters and trust readiness alone. That matches the federal rule, but it removes a
  guard with no primary source behind the removal. (b) Change to OR or to 15/200. A value changes only on a primary
  source for the same use, and none exists for light-duty cars.

## Rows

- **T-AUD-264** (tier 1): relabel the gate's grounding from "standardized (CARB)" to a heuristic with values taken
  from the CARB Clean Truck Check (heavy-duty, OR) and no light-duty rule. Sites: `v3/build_c9_contract.py:117`,
  `v3/gen_c9_synth_seed.py:449`, `v3/reports/V3_C9_REVEAL_CONTRACT_2026-07-06.md:54,181`, and a comment at
  `integration_shim.py:822`. Also fix the contract's maneuver "PID 0x31 / 0x4E": PID $4E is engine run time since
  codes cleared (minutes), not distance.
- **T-AUD-265** (research, not authored): the gate needs PID $30 and $31. If many 1996-2010 cars do not support these
  PIDs, C9 can never confirm health in full mode. Cowork recalls (unverified memory) that early J1979 PID lists did not
  include $30/$31. A research prompt must establish support by model year before any code change.

# Ruling T-AUD-265: support of PIDs $30 / $31 in 1996-2010 petrol cars (C9 reset-age gate reach)

Date: 2026-12-08 (Windows Cowork). Question: `C:/4DApp/external_research/RESEARCH_T-AUD-265_20261208.md` (PS01-PS05).
Answer: `C:/4DApp/external_research/answers/T-AUD-265_20261208.deep.md` (operator-run deep-research tool; the tool is
not named). Claims were extracted by evidence-verifier (haiku) into `C:/4DApp/recheck/scratch/T-AUD-265_claims.md`.
Cowork checked by grep that each quote below is in the answer file. No quote is checked against its source page,
because this session has no live web access.

## The answer
- The answer gives no CSV and no per-claim verdict. It has 14 "other facts", and the verdicts below map them to the
  claims.
- **California, primary law.** 13 CCR § 1968.2(g)(4.2.3) (PDF p. 107) requires both counters: "For all 2005 and
  subsequent model year vehicles using the ISO 15765-4 protocol … distance traveled since fault memory last cleared,
  and number of warm-up cycles since fault memory last cleared". The requirement covers CAN cars from MY 2005 and all
  light- and medium-duty cars from MY 2008.
- **US federal.** "Starting in model year 2008, light-duty vehicles and light-duty trucks must comply with ISO
  15765–4:2005(E)" (40 CFR 86.1806-05). From MY 2005 to MY 2016, federal rules required only basic J1979 data;
  California's § 1968.2 applies nationwide from MY 2017.
- **California BAR Smog Check, light-duty.** "PDTC presence will be ignored if the vehicle has completed at least 15
  warm-up cycles and been driven at least 200 miles since its OBD information was last cleared (as determined by
  Mode $01 PID $30 and $31)". This applies to MY 2010 and newer only.
- **EPA I/M guidance** (diesel, 14,000 lb or less): "If the scan tool or vehicle software does not support checking
  miles traveled and number of warm-up cycles since code clearing, then the vehicle may also pass the readiness
  determination at the state's discretion". The guidance also says a battery disconnect can zero both counters.
- **EU.** Directive 98/69/EC and its successors require only the MI-on distance (PID $21). No EU act makes $30/$31
  mandatory. A scan-tool maker calls them "optional support … primarily implemented to meet EOBD IV".
- PIDs $4D/$4E were defined in J1979 APR2002 "alongside PIDs $30 and $31". The answer does not state when $30 and
  $31 were first defined.

## Verdicts
| claim | verdict | reason |
|---|---|---|
| PS01 (not in 1996 J1979) | UNSOURCED | No source in the answer gives the first edition that defined $30/$31. |
| PS02 (later revision) | UNSOURCED | The APR2002 edition contains them; earlier editions are not quoted. |
| PS03 (US/CA mandate year) | CONFIRMED | California CAN cars from MY 2005; all US light-duty cars from MY 2008 (CAN), through § 1968.2. Federal-only certification before MY 2017 is a gap the answer notes. |
| PS04 (EU mandate) | CONTRADICTED | No EU rule mandates them; they are optional. |
| PS05 (many MY 1996-2004 cars lack them) | PARTLY | EPA guidance confirms that some vehicles do not support them. The answer gives no fleet share. |

## Effect on the app
The C9 gate (`integration_shim._health_confirmation_state`) requires both counters. When either one is absent, it
returns `SENSOR_HEALTH_UNPROVEN_ABSTAIN`. In full mode (MY 1990-2010), the counters are mandatory only for US cars
from MY 2005 (CAN) or MY 2008. Many EU cars and most older cars cannot report them, so C9 can never confirm health on
these cars.

**Decision: add an explicit "not supported by this car" answer for PIDs $30 and $31.** When the user marks both
counters as not supported, the gate skips the counters. The code-clear guard then rests on full readiness: every
supported monitor complete. That is the federal I/M check (40 CFR 85.2222, RULING_T-AUD-263) and EPA's stated fallback
("may also pass the readiness determination"). An empty field still means "not read" and still abstains (fail closed,
no change). A confirmation without the counters carries a visible note that the reset age was not measured.
- Gain: C9 can confirm health on the cars that make up most of the full-mode scope.
- Cost: a new input state, and readiness alone carries the guard on those cars. A battery disconnect clears readiness
  too, so readiness complete still proves that the monitors ran after the clear.
- Lost alternatives: (a) keep abstaining (C9 stays dead for most in-scope cars); (b) treat an empty field as "not
  supported" (an unread value would then pass, which is fail-open).

BAR's MY 2010+ PDTC bypass (15 warm-ups AND 200 miles) is a light-duty rule for another use: it ignores a permanent
DTC. It does not change the T-AUD-263 decision, because the C9 gate requires zero PDTCs anyway. It is recorded here
as context.

## Rows
- **T-AUD-266** (tier 3, guard logic): the "not supported" state for PIDs $30/$31, from the UI to the C9 gate, as
  decided above.

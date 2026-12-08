# Ruling T-AUD-256: input fields per OBD service mode ($01-$0A)

Date 2026-12-08. Ruled by Windows Cowork. Prompt: `C:/4DApp/external_research/RESEARCH_T-AUD-256_20261208.md`.
Answers (operator ran both): `external_research/answers/T-AUD-256_20261208.a.md` (A: the two-level prompt, 71
facts, 51 primary) and `T-AUD-256_20261208.b.csv` (B: the first prompt, one level, 35 facts, 3 primary; 10 rows
quote "N/A", 8 say "unverified memory"). Extraction: `C:/4DApp/recheck/scratch/T-AUD-256_facts.md` (evidence-verifier,
haiku): 19 A-vs-B disagreements.

**Quote status:** no quote is checked word for word (no live web; `check_deep_quotes.py` needs a scrape, none exists).
Most of A's J1979 facts cite an unofficial copy of the 2006 ballot draft. Each fact that a row below acts on is also
my training knowledge (PID $31 in km, the PID $01 bit layout, the PID $13 layout, the Service $04 reset list), so no
row rests on an unchecked quote alone.

**Rule for disagreements:** a `PRIMARY_*` fact wins over an unsourced one. A wins every disagreement that a row uses.
Example: EU CAN is mandatory only with the Euro 6 limits (A F008, Regulation 692/2008) and not about 2009 (B F031,
"unverified memory"). So the full-mode fleet (1990-2010) is mostly pre-CAN in the EU, and $05 can still exist there.

## Per mode

| Mode | A full / basic | Ruling | Row |
|---|---|---|---|
| $01 readiness | INPUT / INPUT | Replace the one yes/no field with per-monitor supported + complete bits (catalyst, heated catalyst, EVAP, secondary air, O2 sensor, O2 heater, EGR). Misfire, fuel and component bits are left out: they always read complete on petrol cars (F011). The old bool is derived from the list, so its reader (C9 health confirmation) stays. | T-AUD-259 |
| $01 PID $31 | second item | **Defect:** J1979 gives PID $31 in km (F013), but the app's field is `miles_since_clear` (unit "miles"), and C9 needs ≥ 200 of it. An EU mechanic types km, so the check is about 1.6x too loose. | T-AUD-258 |
| $01 PID $13 | stands-in-for | In basic mode, PID $13 (O2 sensors present by bank and position, F018) gives the bank count and the downstream O2 sensor without the DNA database. Today basic mode assumes 1 bank and no downstream O2 (app.py basic defaults). | T-AUD-260 |
| $01 recent clear | (reason text) | Covered: C9 health confirmation already refuses "healthy" with warm-ups < 5 or distance < 200 since clear. A's recent-clear sign is a POLICY reading of BAR criteria (F017), not a sourced threshold. No row. Lost alternative: a separate "codes cleared recently" notice (no sourced threshold). | — |
| $02 | OPTIONAL / INPUT | Keep the FF block as it is. The trigger DTC (FF PID $02) gets no field: no lab reads it and `FreezeFrameRecord` has no slot. | — |
| $03, $07 | INPUT / INPUT | Already inputs. No change. | — |
| $04 | NO_INPUT | No field. Add help text: clearing erases readiness, DTCs, freeze frame, $05/$06 results and PIDs $21/$30/$31/$4D/$4E (F030), so read everything before a clear. | T-AUD-261 |
| $05 | OPTIONAL / NO_INPUT | No field now. Which pre-CAN cars answer is UNSOURCED (F035), and no lab reads switch times. Lost alternative: an advanced field with no reader (the no-dead-inputs tests forbid it). | — |
| $06 | OPTIONAL / INPUT | Already an input (repeating rows, signed margin). The signed margin already encodes pass or fail for a minimum or a maximum limit. No change. | — |
| $08 | NO_INPUT | No field (F051-F053: a command; EVAP does not change the gas reading at idle). | — |
| $09 | OPTIONAL / OPTIONAL | No new field. The VIN help text names InfoType $02 as a source for the VIN (ignition on, engine off). IUMPR: no source shows a diagnostic value. | T-AUD-261 |
| $0A | NO_INPUT / OPTIONAL | Keep the existing field (cheap, useful in basic mode). US phase-in MY2010-2012 (F064, F065); no EU rule found (F066). | — |
| UDS | NO_INPUT | No field (maker-specific identifiers). | — |

## Rows registered (strict split, one deliverable each)

- **T-AUD-261** (tier 1): help texts for $04 (what a clear erases) and the VIN field ($09 InfoType $02).
- **T-AUD-258** (tier 2): PID $31 distance in km: UI label and unit, the C9 threshold in km. Survey first: the
  200 threshold's origin and every reader of `miles_since_clear`.
- **T-AUD-259** (tier 2): per-monitor readiness inputs (7 monitors x supported/complete); derive
  `readiness_supported_complete_bool`.
- **T-AUD-260** (tier 3): basic mode reads PID $13 O2 sensor locations to set the bank count and the downstream O2
  sensor. Survey and plan first.

Order: 261, 258, 259, 260.

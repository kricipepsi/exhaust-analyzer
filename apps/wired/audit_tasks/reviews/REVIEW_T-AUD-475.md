# REVIEW T-AUD-475 (re-rule CONFIRMED rulings that cite tier X; Cowork inline 2026-12-11)

**Verdict: done (Cowork inline), score 1, t=1/1.** No implementer; data row, no second review.

## What was ruled (RULINGS.csv, row column T-AUD-475)
- CK0181, RK0031, RK0032 (PID 06-09 trim range), CK0179 (sum of two trims), CW0106 (-40 C floor, A-40):
  CONFIRMED -> PARTLY. L0921/L0915/L0917 are tier X (agent-memory notes, `source_tiers/TIERS_T-AUD-*.csv`).
  S012 (Wikipedia OBD-II PIDs, `SOURCE_REGISTER.csv` tier D) carries the same scaling (`sources/S012.md:64-65,74`);
  tier D supports PARTLY only. Tier A asked in `external_research/RESEARCH_T-AUD-475_20261211.md` Q01-Q02.
- CW0250 (lean O2 > 1.5 % / > 3-4 % with air injection): CONFIRMED -> OPEN; only tier X evidence; prompt Q03.
- CK0445 (MAP > 50 kPa leak): kept CONFIRMED on S036 (tier C, 30-50 kPa normal idle); L0010 (tier X) struck as
  evidence in the note.
- Q01 also carries the 0.39 %/bit DISPUTE (CW0454): S012's 100/128 gives 0.78 %/bit, as Cowork knowledge does.

## Pass
- No CONFIRMED, CONTRADICTED or PARTLY ruling of the seven rests only on tier X.
- `facts.py build` + `check`: OK; CONFIRMED 227 -> 221, PARTLY 413 -> 418, OPEN 758 -> 759.
- Answer row T-AUD-493 registered.

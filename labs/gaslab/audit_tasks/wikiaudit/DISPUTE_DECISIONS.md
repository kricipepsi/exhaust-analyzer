# Operator decisions on the phase 5 DISPUTE list (2026-12-09, chat)

Input to T-AUD-321 (phase 7 fix pack). Anchors are RULINGS.csv claims.

| group | anchors | operator decision |
|---|---|---|
| VVT trim terms | CK0306 CK0307 CK0313 CK0314 CK0316 CK0317 | drop the trim terms (S019) |
| Cranking LTFT band | CK0559 CK0560 CK0572 CK0573 | drop the LTFT band (S030, S027 KAM) |
| OBD-analyser lambda delta | CK0377 CK0382 CK0387 CK0388 | definitive edge +/-0.05 (S040, S038) |
| O2 voltage gates | CK0627 CK0631 CK0657 CK0260 | mean-voltage / no-switching test; no fixed downstream high gate |
| Catalyst | CK0358 CK0284 | CK0358 -> 13.5-14.5 % (S023, = W0442); CK0284 -> > 0.75 after the ratio definition is checked (S037) |
| CT-008 timing retard | CK0338 CK0340 CK0341 | CO2 < 12 % (S032); drop the O2 band |
| Fuel rail pressure | CK0248 | relative test: actual < 75 % of desired (S037 P008A); the fix row states gauge vs absolute kPa |
| Module voltage | CK0240 CK0136 | keep < 12.0 V engine running (Cowork dissent upheld); fact stays OPEN until a charging-system source is found |

Open (held for the paper sweep, operator 2026-12-09): CK0406 exhaust-leak HC, CK0544 NF-002 CO.

## Operator decisions 2026-12-09 (late, chat: "disputes as you recommend")

| group | anchors | operator decision |
|---|---|---|
| Upstream O2 bias (T-AUD-335 DISPUTE) | CK0627 CK0631 | drop the single-reading o2_voltage terms of SF-001/SF-002; bias evidence stays the lambda perception delta (row T-AUD-336) |
| Exhaust-leak HC | CK0406 | no HC rise for an exhaust air leak: dilution lowers HC (S032); drop the hc >= 200 term |
| No-fault CO | CK0535 CK0544 | 0.1 - 0.3 % vol (S001 legal idle limit, S023 healthy); CK0544 rises to at least the S014 analyser MPE 0.06 % |

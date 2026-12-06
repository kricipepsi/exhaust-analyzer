# Fix plan: code ↔ wiki mismatches (from the T-AUD-53..55 and T-AUD-59 triage)

Cowork, 2026-12-06. Input: `mismatch_triage.csv` (107 pairs, accepted): IMPACT 64 (51 CODE, 13 WIKI), ROUND 10
(8 CODE, 2 WIKI), TIER 21 and NOT_SAME 12 (note only, no row). Operator 2026-12-05: fix by impact; values sourced by
firecrawl at a primary source.

## Rulings

- **Source first, then fix (two rows per group).** A sourcing row reads primary sources with firecrawl and writes,
  per pair, the sourced value, URL, quote and the side that is wrong (it can overturn the triage's `fix_side`). The
  fix row then edits only what the sourcing row settled, in every copy of the value (`locations`). Lost: one row
  that measures and commits (the pack's disclose-from-commit split).
- **Strict split** (operator 2026-12-05): one group = one subject, 2-9 pairs.
- **Design thresholds get a ruling row, not a sourcing row (T-AUD-60, 2026-12-06).** G1a sourcing found all 6 pairs
  UNSOURCED: DENSO, Fluke, autotechnician and aa1car state only general behaviour (0.1-0.9 V swing, ~0.45 V pivot,
  450-500 mV bias, stuck at 0 or 1 V), never a stuck/biased trip threshold. Such a value is a design choice inside
  the sourced bounds. So: before a group's sourcing row, Cowork classifies its pairs. A legal limit, a PID encoding or
  a physical constant gets a sourcing row; a diagnostic trip threshold gets one Cowork ruling row that cites the
  sourced bounds and picks the value (the fix row then edits every location). G1a's fix row T-AUD-61 starts with that
  ruling, bounded by `sourcing/G1a.csv` notes and `recheck/.firecrawl/aud60`. Lost: sourcing every group (credits
  and rows spent on values no page states).
- **Order:** groups that decide a verdict or gate (G1-G6) before display-text groups; ROUND batch last.
- **OBDLab additions (T-AUD-59, 2026-12-06).** The OBDLab sheet (T-AUD-36/56/57/58) has 5 MISMATCH rows. RK0014
  → P106 (G1a). RK0062 → P107 (new group G15). RK0087 is a second code copy of P002; RK0088 and RK0204 are code
  copies of P014: added to their `locations` (fix side WIKI, so the code copies stay; the G10 fix row checks them).
  Rows are registered from this list now.
- **Carried findings:** DISPUTE OW0146/OW0229 (2-5 Hz with no rpm; G1b); W0897 dead-cat HC > 100 ppm (G4b);
  W0898 dead-cat CO > 0.5 % (G4b); ERR-CF-006 gate has no upper LTFT bound (code defect, G5c); P047 page ≤ 100 vs
  closing ≤ 300 ppm (G4b); P055/P056 side contested (G9).

## Groups (pairs of `mismatch_triage.csv`)

| group | subject | pairs | side (triage) |
|---|---|---|---|
| G1a | Narrowband O2 voltage thresholds (stuck rich, lean/rich, stoich zone) | P015 P016 P017 P021 P022 P106 | CODE |
| G1b | Narrowband O2 switching frequency (DISPUTE) | P018 P019 P020 | WIKI, WIKI, CODE |
| G2 | Downstream O2 healthy / dead-catalyst voltage | P026 P027 P034 P035 P036 | CODE |
| G3 | No-fault gates (tailpipe CO, NOx) | P048 P062 P063 | WIKI |
| G4a | Post-repair tailpipe ceilings (HC, CO) | P045 P046 P050 P100 | CODE |
| G4b | Feed gas and dead-catalyst thresholds | P047 P049 P079 P080 P081 | CODE (P081 WIKI) |
| G4c | Catalyst tests (Type A misfire, backpressure, IR delta) | P040 P041 P042 | CODE |
| G5a | Fuel trim saturation / rail | P003 P004 P054 | CODE |
| G5b | Negative trim gates (rich faults) | P024 P025 P088 | CODE |
| G5c | Trim gates of worn rings, cam timing, POA | P095 P096 P099 P102 | mixed |
| G6 | Lambda rich / false-lean boundaries | P064 P065 P086 | mixed |
| G7 | MAP idle / worn engine / valve timing | P037 P038 P044 | CODE |
| G8 | Mechanical wear gas signatures | P087 P089 P094 P097 P098 | CODE |
| G9 | Cranking no-start CO2 | P055 P056 | CODE (contested) |
| G10 | Input validation bounds and triangle sum | P002 P014 P051 P085 | WIKI |
| G11 | ECU / sensor texts (charging V, warm ECT, MAF STFT) | P005 P009 P012 | CODE |
| G12 | HIGH_ASSURANCE posterior floor (design value, no web source) | P011 | CODE |
| G13 | DTCLab load bands and IAT-ECT bias | P103 P104 P105 | CODE |
| G14 | ROUND batch align | P001 P013 P039 P043 P052 P059 P060 P061 P068 P075 | 8 CODE, 2 WIKI |
| G15 | OBDLab VE sensor skew threshold (design value, no web source) | P107 | CODE |

G12 and G15 are design decisions, not sourced values: one Cowork ruling row each, no sourcing row. G15: the code
cites wiki §6.4 (> 85 %), and the COMLab vocabulary also says 85 %. G14 is one align row (operator
2026-12-05: one batch), no sourcing row: each pair's tolerance is already cited.

Estimate: 17 sourcing rows + 20 fix rows = 37 rows (tiers 2-3), with the OBDLab additions.

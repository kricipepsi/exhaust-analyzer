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
- **Pair classification (2026-12-06, T-LOOP-35 session).** The T-AUD-60 rule applied by the triage's
  `wiki_class`: `DIAGNOSTIC_THRESHOLD` and `INTERNAL_PARAMETER` are ruled (a design value inside sourced or
  cited bounds); `TYPICAL_RANGE` and `PHYSICAL_CONSTANT` are sourced. A ruling-only group's first row becomes
  a Cowork ruling row (inline; firecrawl only for a bound no row has sourced). A mixed group's sourcing row
  reads only its sourced pairs; its fix row starts with the ruling for the rest (the T-AUD-61 pattern).
  Lost: one class per group (would source 25 threshold pairs no page states, or rule 15 typical values
  pages do state).

  | group | first row | sourced | ruled |
  |---|---|---|---|
  | G1b | T-AUD-62 sourcing (mixed) | P018 P019 | P020 |
  | G2 | T-AUD-64 sourcing | P026 P027 P034 P035 P036 | - |
  | G3 | T-AUD-66 sourcing | P048 P062 P063 | - |
  | G4a | T-AUD-68 sourcing (mixed) | P045 P046 | P050 P100 |
  | G4b | T-AUD-70 sourcing (mixed) | P047 P049 | P079 P080 P081 |
  | G4c | T-AUD-72 ruling | - | P040 P041 P042 |
  | G5a | T-AUD-74 ruling | - | P003 P004 P054 |
  | G5b | T-AUD-76 ruling | - | P024 P025 P088 |
  | G5c | T-AUD-78 ruling | - | P095 P096 P099 P102 |
  | G6 | T-AUD-80 ruling | - | P064 P065 P086 |
  | G7 | T-AUD-82 sourcing | P037 P038 P044 | - |
  | G8 | T-AUD-84 ruling | - | P087 P089 P094 P097 P098 |
  | G9 | T-AUD-86 ruling | - | P055 P056 |
  | G10 | T-AUD-88 sourcing (mixed) | P051 | P002 P014 P085 |
  | G11 | T-AUD-90 sourcing (mixed) | P005 | P009 P012 |
  | G13 | T-AUD-92 ruling | - | P103 P104 P105 |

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

## COMLab docs suspects (T-AUD-103, Windows Cowork, 2026-12-06)

The 34 `suspect` rows of `labaudit/comlab_docs_claims.csv`, triaged in `codeaudit/docs_suspect_triage.csv`
(class, fix side, group, rationale). Enum sizes measured from code on 2026-12-06: DTCRoutingTag 17 (dtclab and
comlab), O2FailureMode 4, UpstreamO2Type 5, FaultFamily 12, FaultFamilyLit 16; registry max bonus_on_dtc_match 0.3.

| group | subject | claims | side | row |
|---|---|---|---|---|
| G16 | Doc enum counts (UpstreamO2Type 4 -> 5; DTCRoutingTag 19 -> 17) | CD0148 CD0224 CD0281 | DOC | T-AUD-133 |
| G17 | Wiki enum counts (TW0051 DTCRoutingTag 18 -> 17; CW0084 O2FailureMode 7 -> 4) | CD0225 CD0714 CD0715 CD0732 CD0741 CD1277 CD0905 CD1227 CD1298 | WIKI | T-AUD-134 |
| G18 | Doc trim envelope ±254 -> −200…+198.4 | CD0279 CD1224 | DOC | T-AUD-135 |
| G19 | bonus_on_dtc_match schema cap le=1.0 -> 0.5 (LLD §8.1) | CD0230 CD0354 | CODE | T-AUD-136 |
| G20 | Era / model-year bounds | CD0130 CD0622 CD0630 CD0687 CD0906 CD0983 CD0984 CD0985 | operator ruling owed | T-AUD-138 |
| G21 | Sourcing: DTC confirmation trips (DISPUTE TW0020), catalyst light-off (DISPUTE W1128) | CD0744 CD1038 | SOURCE | T-AUD-137 |

Closed without a fix: covered by T-AUD-89 (CD0223 CD0958) and T-AUD-95 (CD0920 CD0956); NOT_SAME CD0228; ROUND
CD0679 CD1062 CD1073.

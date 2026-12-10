# T-AUD-409 survey: MF-001 / MF-005 O2 floor (`o2 >= 1.5`, SUGGESTIVE)

Claims CK0514 and CK0528 (`apps/wired/audit_tasks/codeaudit/claims_comlab.csv:412`, `:426`), fact F0246
(`labs/gaslab/audit_tasks/wikiaudit/FACTS.csv:247`). Read-only. Paths are from `C:/4DApp/repo`; source paths are short
for `labs/gaslab/audit_tasks/wikiaudit/sources/S0NN.md`.

The rule under audit (First action output, `labs/comlab/registry/rules/misfire.json:26-29` and `:296-299`):
`"pid": "o2",` `"operator": "ge",` `"value": 1.5,` `"tier": "SUGGESTIVE",`. The rule gives `"units": "%"`
(misfire.json:30) and names no sampling point (pre- or post-catalyst).

## Q1 Verdicts

| row | verdict | what it says is wrong |
|---|---|---|
| `labs/gaslab/audit_tasks/wikiaudit/verdicts.csv:92` CK0514 | PARTLY, S023 | Direction holds: "Confirms elevated O2 alongside HC in misfire above healthy 0-0.35 % (S023) and < 1 % (S032, S035)". Wrong: "1.5 % is 50 % above the 1 % ceiling (> 20 % away). Note S034 gives 1-2 % good O2; see Disputes." |
| `verdicts.csv:98` CK0528 | PARTLY, S023 | "Same MF-001 O2 >= 1.5 % gate as CK0514" (it is the MF-005 row): same finding, "> 20 % above 1 % ceiling; see Disputes." |
| `verdicts.csv:465` W0419 | PARTLY, S066 | Quote "der misfire would spew about 2.5% O2"; source_value "about 2.5% O2 (V8 single-cylinder misfire); about 5% O2 (4-cylinder)". Wrong: the source gives worked examples "rather than a > 3.0 %vol IGNITION_MISFIRE threshold" (the wiki gate). |

Old ruling, `git show 98ccc0f6:labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv` row CK0484 (output line 82):

```
CK0484,PARTLY,"scale with cylinder count: one dead cylinder adds about 21 %/n O2 pre-cat (S040: 6-cyl about 4.0 %; S066: V8 about 2.5 %, 4-cyl about 5 %)",FIX,T-AUD-320,"Disagreement resolved: the CONFIRMED gate (< 4.0 %, S040) holds for a 6-cylinder; S066 shows the rise depends on cylinder count, so the wiki > 3.0 % misses a V8 single misfire and the code >= 1.5 % (CK0514, CK0528) admits healthy readings near 1 %."
```

What it says is wrong with the code edge: ">= 1.5 % ... admits healthy readings near 1 %". It ruled MW-007 only and left
CK0514 / CK0528 open (FACTS.csv:247: `CK0514=PARTLY CK0528=PARTLY`).

## Q2 Healthy O2

| source:line | quote | value | pre/post cat | engine state |
|---|---|---|---|---|
| S023.md:37-38 | "Readings that would indicate a properly functioning engine and converter (at idle)" / "o2<br>0 - .35%" | 0-0.35 % | tailpipe, working converter | idle |
| S023.md:39-40 | "properly functioning engine, but a converter that is not lighting off" / "o2<br>.3 - .7%" | 0.3-0.7 % | tailpipe, converter not lit | not stated (same table as idle) |
| S023.md:47 | "O2 \| <.5% Balanced with <.5 CO, but normally not zero" | < 0.5 % | "The converter works best wih" (S023.md:44): converter feed | not stated |
| S032.md:261-262 | "Good O2 reading at the tailpipe should be" / "under 1%." | < 1 % | tailpipe | not stated |
| S035.md:15 | "O2 – Oxygen. Less is better, more indicates problems with A/F Ratio, intake leaks, misfires. Look for 1% or less." | <= 1 % | not stated (tailpipe probe implied, not said) | not stated |
| S040.md:72-73 | "Baseline Tailpipe Before Misfire" / "\| 0 \| 0 \| 15.84 \| 0.48 \| 0.02 \| 1.023 \|" | 0.48 % | tailpipe (post-cat) | not stated |
| S040.md:70-71 | "Baseline Pre-Catalyst Before Misfire" / "\| 0 \| 200 \| 14.40 \| 1.12 \| 0.58 \| 1.028 \|" | 1.12 % | pre-catalyst | not stated |
| S040.md:163-164 | "O<sub>2</sub> is .48%" / "(around .5% is typical)" | ~0.5 % | tailpipe (S040.md:161 "tailpipe readings before the misfire") | "typical numbers for a good-running late-model engine" (S040.md:165-166) |
| S040.md:234-235 | "Usually, a good-running engine will have about" / ".5% O<sub>2</sub> at the tailpipe." | ~0.5 % | tailpipe | not stated |
| S034.md:573 | "O2 is displayed as a percentage and is used as a lean indicator. Good O2 readings are typically in the 1 to 2% range." | 1-2 % | not stated | not stated |

S034's "1 - 2 % good O2" (verdicts.csv:199, CK0475 source_value) comes from S034.md:573, quoted above. The paragraph
names no engine state, no speed, no catalyst position and no engine era. The surrounding text only says the probe goes
in the tailpipe (S034.md:535: "exhaust gas readings are obtained by inserting a small probe into the tailpipe while
the engine is running") and mentions carbureted engines (S034.md:565, :583). It describes "good" readings of an engine
in general; it is the only source that puts a healthy value at or above 1 %.

## Q3 Misfire O2

| source:line | quote | value | misfire type | catalyst effect |
|---|---|---|---|---|
| S040.md:64-65 | "6-Cyl Expected Gas Values (Pre-Catalyst)" / "\| 1 \| 3900 \| 12.50 \| 3.50 \| ? \| 1 \|" | 3.50 % expected | single dead cylinder, 6-cyl | pre-cat |
| S040.md:66-67 | "Actual Measured Pre-Catalyst" / "\| 1 \| 2482 \| 11.83 \| 3.94 \| 1.16 \| 1.052 \|" | 3.94 % | single dead cylinder, 6-cyl ("I created an ignition misfire on one cylinder", S040.md:158-159) | pre-cat |
| S040.md:68-69 | "Actual Measured Post-Catalyst" / "\| 1 \| 817 \| 15.37 \| 0.44 \| 0.44 \| 0.98 \|" | 0.44 % | same single dead cylinder | post-cat: O2 falls from 3.94 to 0.44, below the healthy tailpipe baseline 0.48 (S040.md:73) |
| S040.md:236-239 | "a 6-cylinder is missing on" / "one cylinder, then the singlecylinder O<sub>2</sub> output should be" / "21% divided by 6, or 3.5%." | 21 %/n | single dead cylinder | pre-cat (row label S040.md:64) |
| S040.md:289-293 | "The catalytic converter" ... "It burned more of" / "the unburned fuel, CO and" / "O<sub>2</sub>" | qualitative | same | the converter consumes the misfire O2 |
| S066.md:7 | "line 239: der misfire would spew about 2.5% O2" | ~2.5 % | single cylinder, V8 per verdicts.csv:465 ("V8 single-cylinder misfire") | not in excerpt |
| verdicts.csv:465 (source_value only) | "about 5% O2 (4-cylinder)" | ~5 % | single cylinder, 4-cyl | not in S066.md excerpt (S066.md:5 "Excerpt only") |
| S032.md:270 | "Ignition misfire \| Large increase \| Some decrease \| Some Decrease \| Some-large increase" | qualitative | ignition misfire | not stated |
| S032.md:259-260 | "As the engine goes to the lean misfire conditions, around 16.0 to 1 O2 will rise" / "drastically." | qualitative | lean misfire (partial) | not stated |
| S032.md:52-53 | "Lean misfires are not consistent like a loss of ignition and won't" / "cause the HC to raise to the level of an ignition misfire." | no O2 value | intermittent / lean misfire | not stated |
| S032.md:114-117 | "with the exception of misfires, ... the extra air causes the O2 sensor to see a false lean signal, and the computer enriches the mixture to compensate, causing both the CO and O2, to be elevated." | qualitative | misfire | not stated |
| S035.md:37 | "The Gas Analyzer will show high HC (unburned fuel) along with high O2 (air)." | qualitative | ignition misfire | not stated |
| S023.md:49 | "If high HC readings exist along with O2 readings, a misfire or cylinder imbalance may be inferred" | qualitative | misfire or imbalance | "may cause the converter to overheat" |
| S023.md:46 | "Single cylinder misfire in a 4-cylinder engine reduces reading by 25%" | CO2 only, no O2 value | single cylinder, 4-cyl | not stated |

No source gives a numeric O2 value for an intermittent or partial misfire. S034 gives no misfire O2 value
(`grep -n -i "misfire" S034.md` hits only S034.md:525, a scan-tool sentence).

## Q4 Corpus

Command (from `C:/4DApp/repo`; script in `C:/4DApp/recheck/t409_q4.py`, reads the CSV only):

```python
import csv, sys, collections
rows = list(csv.DictReader(open(sys.argv[1], newline="", encoding="utf-8")))
print("rows", len(rows))
print("families", dict(collections.Counter(r["expected_fault_family"] for r in rows)))
for fam in ("no_fault", "misfire"):
    sel = [r for r in rows if r["expected_fault_family"] == fam]
    vals = [float(r["gas_o2"]) for r in sel if r["gas_o2"].strip()]
    absent = len(sel) - len(vals)
    print(fam, "cases", len(sel), "gas_o2 present", len(vals), "absent", absent)
    if vals:
        print("  min", min(vals), "max", max(vals), ">=1.5", sum(v >= 1.5 for v in vals))
        print("  sorted", sorted(vals))
```

```
$ /c/4DApp/.venv/Scripts/python -I /c/4DApp/recheck/t409_q4.py apps/wired/v7/data/cases_petrol_v7.csv
rows 314
families {'lean_condition': 59, 'misfire': 64, 'rich_mixture': 37, 'sensor_fault': 25, 'catalyst_failure': 17, 'cam_timing': 11, 'exhaust_leak': 10, 'ignition_fault': 4, 'no_fault': 20, 'ecu_fault': 31, 'mechanical_wear': 10, 'invalid_input': 20, 'non_starter': 6}
no_fault cases 20 gas_o2 present 20 absent 0
  min 0.1 max 2.0 >=1.5 1
  sorted [0.1, 0.1, 0.1, 0.2, 0.2, 0.25, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.4, 0.5, 0.55, 0.6, 0.6, 2.0]
misfire cases 64 gas_o2 present 64 absent 0
  min 0.0 max 6.0 >=1.5 40
  sorted [0.0, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.15, 0.15, 0.2, 0.2, 0.2, 0.2, 0.2, 0.5, 0.8, 0.8, 0.8, 0.8, 1.0, 1.0, 1.0, 1.2, 1.2, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 1.8, 2.3, 2.5, 2.8, 3.0, 3.2, 3.2, 3.2, 3.2, 3.2, 3.5, 3.5, 3.5, 3.5, 3.5, 3.5, 3.8, 3.8, 4.0, 4.0, 4.0, 4.2, 4.5, 4.5, 4.5, 4.5, 4.5, 4.5, 5.0, 5.0, 5.0, 5.0, 5.5, 6.0]
```

| family | cases | gas_o2 present | min | max | `>= 1.5` |
|---|---|---|---|---|---|
| no_fault | 20 | 20 | 0.1 | 2.0 | 1 |
| misfire | 64 | 64 | 0.0 | 6.0 | 40 |

The one no_fault case at or above 1.5:

```
$ /c/4DApp/.venv/Scripts/python -I -c "...case_id, tag, source_ref, gas_o2, gas_hc, expected_state for no_fault with gas_o2 >= 1.5"
{'case_id': 'case_014', 'tag': 'viable', 'source_ref': 'cases/cases_petrol_master_v5.csv:case_014'} 2.0 55 insufficient_evidence
```

From the sorted lists: 19 of 20 no_fault values are <= 0.6; 24 of 64 misfire cases are below 1.5 (14 are <= 0.5).
Under the alternative edge `> 1.0` (Q5), misfire cases matching are 42 (40 plus the two 1.2 values) and no_fault
cases matching stay 1 (case_014). Corpus values are not sources (R4); they show impact only.

## Q5 Proposal

**Not CONFIRMED.** Both CONFIRMED conditions fail on a quoted source:
- 1.5 is not above every sourced healthy value: S034.md:573 "Good O2 readings are typically in the 1 to 2% range."
  1.5 sits inside that range. All other healthy values are at or below 1.12 (S040.md:71, pre-cat) and at or below
  1 % at the tailpipe (S032.md:261-262, S035.md:15, S023.md:38, S040.md:73).
- 1.5 is not below every sourced misfire value: S040.md:68-69 "Actual Measured Post-Catalyst" /
  "| 1 | 817 | 15.37 | 0.44 | 0.44 | 0.98 |". Behind a working converter a single-cylinder misfire reads 0.44 %, below the
  healthy tailpipe baseline 0.48 (S040.md:73). No O2 edge separates these two rows. All pre-cat misfire values are
  above 1.5: 3.94 (S040.md:67), 3.5 (S040.md:65, :239), ~2.5 V8 (S066.md:7).

**FIX candidate: `o2 > 1.0` (SUGGESTIVE, unchanged tier).** It rests on S032.md:261-262 "Good O2 reading at the
tailpipe should be" / "under 1%." and S035.md:15 "Look for 1% or less." This is the ceiling both verdicts measure 1.5
against (verdicts.csv:92, :98 "1.5 % is 50 % above the 1 % ceiling"). Every tailpipe healthy value except S034 sits
at or below it (S023.md:38 0-0.35; S023.md:40 0.3-0.7; S040.md:73 0.48). Every sourced pre-cat single-cylinder
misfire value sits above it (S040.md:67 3.94; S066.md:7 ~2.5).

Points Cowork must rule; I leave them open:
- `OPEN:` the S034 dispute. S034.md:573 (1-2 % good, no engine state) contradicts S032.md:262 and S035.md:15. Any edge
  at or below 2.0 conflicts with S034. Settle by a Cowork ruling on S034's weight (it is a TRADE row,
  `labs/gaslab/audit_tasks/wikiaudit/sources.csv:32`); no further source in sources.csv gives an engine state for it:
  `grep -n -i "o2\|oxygen" labs/gaslab/audit_tasks/wikiaudit/sources/S034.md`.
- `OPEN:` sampling point. The rule (misfire.json:26-31) names no pre- or post-catalyst position. If the `o2` input is
  pre-cat, the healthy pre-cat baseline 1.12 (S040.md:71) is above `> 1.0`, and the current 1.5 separates S040's
  pre-cat rows (1.12 healthy vs 3.94 misfire) better. Settle by reading the `o2` pid definition:
  `grep -n -i "o2" labs/gaslab/docs/GAS_VOCABULARY.md` (§2 is the rule's `wiki_ref`).
- `OPEN:` the CK0484 cylinder-count scaling ("about 21 %/n O2 pre-cat", RULINGS.csv@98ccc0f6 row CK0484) gives a
  per-engine edge (S040.md:239 "21% divided by 6, or 3.5%"). A single SUGGESTIVE floor cannot carry it unless the rule
  takes a cylinder count. Settle by checking whether MF-001 / MF-005 receive a cylinder count:
  `grep -n -i "cylinder" labs/comlab/registry/rules/misfire.json`.

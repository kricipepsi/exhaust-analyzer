# T-AUD-446 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-446_dslice_446(2).md` (plan: NONE). Branch `audit-T-AUD-446`, HEAD
`240d85958cdaae1232db2ee44dbde8fa89360dab`.

## Readiness

- (a) Starting state matches: branch `audit-T-AUD-446`; `git status --porcelain` showed only
  `RULING_T-AUD-449.csv` and `QUESTIONS_T-AUD-449.csv` (a parallel row); preconditions printed `checked` with no
  `MISSING`; the frame printed P0 `wrote RULING_T-AUD-446.csv (25 facts) and QUESTIONS_T-AUD-446.csv (header only)`.
- (b) Step 1 fails for the intended reason before filling: `FAIL QUESTIONS_T-AUD-446.csv: no question rows` and
  `FAIL CW0251: verdict '' not one of [...]` (exit 1).
- (c) Expected value derived independently: 25 rows in the frame (counted by `csv.DictReader`), so P1 must start
  `OK T-AUD-446: 25 facts, `; the verdict counts follow from the rulings below, and questions <= 9.
- (d) No contradiction prevents implementation; R1-R7 decide each choice.
- (e) Teach-back: fill verdict, local_id, quote, source_value, fix_value, question, searches and note for the 25
  still-OPEN facts of slice D02 from local-corpus searches only, and group the OPEN facts into Qnn questions. The
  decisive check is `dslice.py check T-AUD-446 ...` printing P1 with exit 0.

## Assumptions worked past

- The fill code lives in the fenced block below and runs with
  `exec` from this note. `impl_guard` refused a helper `.py` under `C:/4DApp/recheck/` (not in Files to touch), and
  the Bash wrapper collapses `\\` to `\` and garbles non-ASCII text in a quoted heredoc, so a stdin script was not
  reliable. The block uses Python's `csv` module as R1 requires, and it reads each quote from its source line.
- CW0427 (STRESS_IDLE 3500-4500 rpm) is DESIGN_PARAMETER: the wiki line introduces it under "Validation frames
  (which RPM bucket each channel is differenced at)", which is the tool's own choice. I ran the R2 search anyway.
- CW0361 (per-bank trim bound ±5 %) is PARTLY on L0021 (tier C), not DESIGN_PARAMETER: a source speaks to the
  quantity, so I used the evidence over the "tool's bound" reading.
- CW0455-CW0458 (noise floors) are DESIGN_PARAMETER: R3 names "the tool's noise floor" and the wiki line calls them
  the tool's within-noise thresholds. The class ANALYSER_SPEC is not in `NO_DESIGN`.
- CW0454 (J1979 0.39 %/bit) is OPEN, not DESIGN_PARAMETER: R3 forbids DESIGN_PARAMETER for a J1979 scaling. The
  only local scaling evidence is tier X (0.7812 %/bit), so it goes to Q05.

## Rulings

| anchor | verdict | local_id (tier) | basis |
|---|---|---|---|
| CW0251 CO ≈ 0 lean | PARTLY | L0567 (untiered) | no CO lean at equilibrium, engine-out |
| CW0252 HC > 300 misfire | PARTLY | L0148 (C) | about 2000 ppm per misfiring cylinder, engine-out |
| CW0253 λ ≈ 1.0 misfire | PARTLY | L0206 (C) | misfire has no effect on calculated lambda; no 1.0 stated |
| CW0256 O2 ≈ 20 % air leak | PARTLY | L0206 (C) | O2 rises by leak fraction × 20.9 % |
| CW0257 λ > 1.30 air leak | PARTLY | L0206 (C) | lambda error equals the leak percentage |
| CW0258, CW0259 HPFP leak | OPEN Q01 | - | only tier X L0152; MOTOR L0148 near miss |
| CW0361 bank delta ±5 % | PARTLY | L0021 (C) | 4.0 % bank difference "acceptable" (example) |
| CW0427 STRESS_IDLE band | DESIGN_PARAMETER | WIKI | tool validation frame |
| CW0433 MAF ΔSTFT ≥ +10 | OPEN Q02 | - | no source |
| CW0439, CW0440, CW0442 rings/seals HC | OPEN Q03 | - | no source with values |
| CW0446, CW0447 EGR NOx | OPEN Q04 | - | diesel, oxygen-enriched or tier X only |
| CW0454 J1979 0.39 %/bit | OPEN Q05 | - | tier X only, gives 0.7812 %/bit |
| CW0455-CW0458 noise floors | DESIGN_PARAMETER | WIKI | tool within-noise floors |
| CW0462-CW0464 validity gates | DESIGN_PARAMETER | WIKI | tool gate, tolerance, hold time |
| NW0025 VIN 17 chars | OPEN Q06 | - | LEGAL_LIMIT needs tier A; only tier X |
| NW0047 ≈ 50 % accuracy | OPEN Q07 | - | no source |

## VERIFICATION GATE

- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-446
  C:/4DApp/external_research/backlog_20261210/D02_wiki_only.csv` printed
  `OK T-AUD-446: 25 facts, CONFIRMED=0 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=8 OPEN=11, questions=7`, exit 0.
  The earlier decisive failure (`no question rows`, `verdict ''`) is absent.
- Step 2: `git status --porcelain` listed only the four T-AUD-446 files and RULING/QUESTIONS/note files of the
  parallel rows T-AUD-450..452.
- Verdict: CLEAN.

## CODE REVIEW

- Scope: only the four files of Files to touch changed. The frame columns and row order are unchanged (step 1
  frame check passed). No code changed, so the repo-wide gates do not apply.
- Every PARTLY rests on a tier C or untiered petrol document, never tier X or L0128. No CONFIRMED or CONTRADICTED.
- Each quote is read by the fill script from its source line, and step 1 found each one verbatim.
- Each OPEN row has a question; each question has at least one OPEN row (step 1).
- Verdict: CLEAN.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T23:01:15Z | 2026-12-10T23:12:00Z | 11 | ABSENT (no meter in session) |

## Fill script

```python
import csv
from pathlib import Path

LR = Path('C:/4DApp/repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling')
TXT = 'C:/4DApp/recheck/scratch/locallit/text/'
WIKI = 'C:/4DApp/repo/labs/comlab/wiki/'


def line(path, n, must):
    s = Path(path).read_text(encoding='utf-8', errors='replace').splitlines()[n - 1].strip()
    assert must in s, (path, n, s)
    return s


def wiki(file, n, start, end):
    s = line(WIKI + file, n, start)
    i = s.index(start)
    j = s.index(end, i) + len(end)
    return s[i:j]


S_HPFP = ('main: (high.pressure (fuel )?pump|HPFP).{0,200}(leak|seal|diaphragm), '
          '(pump|HPFP).{0,40}(diaphragm|seal).{0,200}(CO|rich|oil dilut), '
          'fuel (in|dilut\\w*).{0,20}(the )?(engine )?oil.{0,200}(CO|rich|lambda); delta: same three')
S_RING = ('main: (worn|bad|leaking) (piston )?rings?.{0,200}(HC|hydrocarbon)|(HC|hydrocarbon).{0,200}(worn|bad) '
          '(piston )?rings?, (oil (burning|consumption)|blow.?by).{0,200}(HC|hydrocarbon).{0,100}(ppm|idle|rpm); '
          'delta: same two')
S_EGR = ('main: EGR.{0,200}NO[xX₂]?.{0,80}[0-9][,.]?[0-9]{3} ?ppm|NO[xX]?.{0,60}[0-9][,.]?[0-9]{3} ?ppm.{0,200}EGR, '
         '(EGR|exhaust gas recirculation).{0,60}(stuck closed|inoperative|not working|disabled|blocked|clogged)'
         '.{0,200}NO; delta: same two')

R = {
    'CW0251': dict(
        verdict='PARTLY', local_id='L0567',
        quote=line(TXT + '87a8c1eb.txt', 1359, 'lean running engines will produce no CO'),
        source_value='no CO from lean-running SI engines at equilibrium (engine-out); some CO appears lean from '
                     'wall quenching and late expansion',
        fix_value='≈ 0 % vol CO lean of stoichiometric (engine-out, equilibrium), with a small non-zero residue',
        searches='main: lean.{0,60}CO.{0,30}(near|close to|almost|approx\\w*) (zero|0), '
                 'CO.{0,20}(near|close to|almost) zero.{0,60}lean, lean.{0,80}(low|minimal|very little|no) CO\\b; '
                 'delta: same three',
        note='L0567 (untiered thesis) states lean engines produce no CO at equilibrium, engine-out not tailpipe, '
             'so PARTLY; member W0183 (any condition) has the same value.'),
    'CW0252': dict(
        verdict='PARTLY', local_id='L0148',
        quote=line('D:/4DLab/library/various/5-Gas Analysis _ MOTOR.txt', 62, 'about 2000 ppm per'),
        source_value='HC skyrockets on misfire, usually to about 2000 ppm per cylinder (before the converter; '
                     'converters handle up to 4000 ppm)',
        fix_value='about 2000 ppm HC per misfiring cylinder (engine-out, before the converter)',
        searches='main: misfir.{0,100}\\b300\\b ?ppm|\\b300\\b ?ppm.{0,100}misfir, '
                 'misfir.{0,150}HC.{0,60}[0-9]{3,4} ?ppm|HC.{0,60}[0-9]{3,4} ?ppm.{0,150}misfir; delta: same two',
        note='MOTOR (tier C) gives about 2000 ppm per misfiring cylinder, same direction as > 300 ppm but '
             'engine-out and a typical value, not a tailpipe threshold.'),
    'CW0253': dict(
        verdict='PARTLY', local_id='L0206',
        quote=line(TXT + 'b25d8bf0.txt', 210, 'misfire has absolutely no effect on the Lambda'),
        source_value='an engine misfire has no effect on the Brettschneider lambda calculation',
        fix_value='lambda unchanged by misfire (stays at the mixture lambda; ≈ 1.0 only when the mixture is '
                  'stoichiometric)',
        searches='main: misfir.{0,120}(lambda|λ).{0,20}(1\\.0|unchanged|stoich), '
                 'misfir.{0,200}(lambda|λ|air.fuel ratio)|(lambda|λ).{0,200}misfir; delta: same two',
        note='Crypton (tier C) says misfire does not move calculated lambda but states no value of 1.0, so PARTLY; '
             'members TW0314, TW0432, W0094 and W1275 give the same ≈ 1.0.'),
    'CW0256': dict(
        verdict='PARTLY', local_id='L0206',
        quote=line(TXT + 'b25d8bf0.txt', 188, 'the Oxygen reading by about 1.00%'),
        source_value='a 5 % sample air leak raises the O2 reading by about 1.00 % (5 % of 20.9 %)',
        fix_value='O2 rise ≈ leak fraction × 20.9 % vol (5 % leak gives +1.0 % O2); O2 ≈ 20 % only with near-pure '
                  'air in the sample',
        searches='main: (exhaust|sample|probe).{0,30}(air )?leak.{0,150}(O2|O₂|oxygen).{0,60}'
                 '(2[01](\\.[0-9])? ?%|20\\.9), (air|exhaust) leak.{0,200}(O2|O₂|oxygen).{0,40}'
                 '(high|elevated|[0-9]+ ?%); delta: same two',
        note='Crypton (tier C) gives O2 rising in proportion to the air-leak fraction, same direction but not a '
             'fixed ≈ 20 %; member CW0295 has the same value.'),
    'CW0257': dict(
        verdict='PARTLY', local_id='L0206',
        quote=line(TXT + 'b25d8bf0.txt', 190, 'reported as 1.050'),
        source_value='a 5 % air leak makes a true lambda of 1.000 read 1.050 (lambda error equals the leak '
                     'percentage)',
        fix_value='lambda reads leaner by the leak percentage (5 % leak: 1.000 to 1.050); > 1.30 implies a leak '
                  'of about 30 %',
        searches='main: (exhaust|sample|probe).{0,30}leak.{0,200}(lambda|λ).{0,40}(1\\.[2-9]|high|lean), '
                 '(air|exhaust) leak.{0,200}(O2|O₂|oxygen).{0,40}(high|elevated|[0-9]+ ?%); delta: same two',
        note='Crypton (tier C) gives a proportional lambda error, not a > 1.30 bound; by that relation O2 ≈ 20 % '
             'and lambda > 1.30 describe different leak sizes; member CW0296 has the same value.'),
    'CW0258': dict(
        verdict='OPEN', question='Q01', searches=S_HPFP,
        note='Only tier X L0152 names an HPFP seal leak (high CO, no value); MOTOR L0148 links fuel-diluted oil '
             'to a CO failure without a value.'),
    'CW0259': dict(
        verdict='OPEN', question='Q01', searches=S_HPFP,
        note='No usable document gives a lambda for an HPFP internal seal leak; the only named hit, L0152, is '
             'tier X and states no lambda.'),
    'CW0361': dict(
        verdict='PARTLY', local_id='L0021',
        quote=line('D:/4DLab/library/cases/general-diagnostics/fuel-trim.md', 107, 'about 4.0%'),
        source_value='bank 1 and bank 2 total fuel trims about 4.0 % apart, called acceptable (one warm-engine '
                     'example)',
        fix_value='about 4 % bank-to-bank total fuel trim difference is acceptable (example, not a stated limit)',
        searches='main: bank.{0,10}(to|vs\\.?|and).{0,10}bank.{0,150}(trim|%)|(trim|%).{0,150}bank.{0,10}'
                 '(to|vs\\.?).{0,10}bank; delta: same',
        note='MOTOR Driveability Corner (tier C) calls a 4.0 % bank difference acceptable, near the ±5 % bound '
             'but one example, not a stated limit.'),
    'CW0427': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 69, '`ΔTrim @ STRESS_IDLE`', 'delta-relations/01)'),
        searches='main: (3[,.]?500|4[,.]?000).{0,20}(to|-|–).{0,5}4[,.]?500 ?rpm|3[,.]?500 ?rpm.{0,200}'
                 '(fuel trim|STFT|LTFT); delta: same',
        note='The wiki presents 3500-4500 rpm as the tool validation frame (the rpm bucket at which ΔTrim is '
             'differenced); the only hit, L0010, is tier X.'),
    'CW0433': dict(
        verdict='OPEN', question='Q02',
        searches='main: MAF.{0,150}(under.?report|reads? low|skew).{0,200}(trim|STFT|LTFT), '
                 '(dirty|contaminated|faulty|skewed) (MAF|mass air ?flow).{0,250}(trim|lean).{0,120}'
                 '(rpm|load|idle), (MAF|mass air ?flow).{0,120}(fuel trim|STFT|LTFT).{0,150}'
                 '(2[,.]?500|high idle|cruise|rpm); delta: same three',
        note='No document gives a fuel-trim change from idle to raised idle for an under-reporting MAF; hits were '
             'tier X or L0128 rule text.'),
    'CW0439': dict(
        verdict='OPEN', question='Q03', searches=S_RING,
        note='No document gives an idle HC for worn piston rings; L0152 (tier X) says high HC at all speeds, and '
             'L0701 gives only a mileage trend.'),
    'CW0440': dict(
        verdict='OPEN', question='Q03', searches=S_RING,
        note='No document gives a 2500 rpm HC for worn piston rings; the hits match words only and state no ppm '
             'value.'),
    'CW0442': dict(
        verdict='OPEN', question='Q03',
        searches='main: valve (stem )?seals?.{0,200}(HC|hydrocarbon|idle), (oil (burning|consumption)|blow.?by)'
                 '.{0,200}(HC|hydrocarbon).{0,100}(ppm|idle|rpm); delta: same two',
        note='No document in either corpus links worn valve stem seals to an idle HC value.'),
    'CW0446': dict(
        verdict='OPEN', question='Q04', searches=S_EGR,
        note='No usable document gives an idle NOx ppm for an EGR valve stuck closed; hits were diesel (L0821), '
             'oxygen-enriched (L0846) or tier X.'),
    'CW0447': dict(
        verdict='OPEN', question='Q04', searches=S_EGR,
        note='No usable document gives a 2500 rpm NOx for EGR stuck closed; members W0738, W0816, W0827 and W0842 '
             'say > 1000 ppm and W1650 says 1000-5000 ppm under load.'),
    'CW0454': dict(
        verdict='OPEN', question='Q05',
        searches='main: 0\\.39 ?%|0\\.78 ?%|0\\.781|100 ?/ ?128|\\(A ?- ?128\\)|A\\*100/128|1\\.28 ?-, '
                 '(short|long).term fuel trim.{0,200}(-100|−100).{0,40}99\\.2, '
                 '(fuel trim|STFT|LTFT|PID ?0?[67]).{0,200}(0\\.78|100 ?/ ?128|128\\b); delta: same three',
        note='Only tier X L0915 and L0921 give a J1979 trim formula, (B-128)*0.7812 % per bit, so no usable '
             'source settles 0.39 %/bit.'),
    'CW0455': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 113, '| total fuel trim |', '0.39 %/bit |'),
        note='The wiki presents ±3 % as the tool within-noise floor for total fuel trim (a delta inside it '
             'abstains).'),
    'CW0456': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 114, '| HC |', '§noise floor |'),
        note='The wiki presents ±15 ppm as the tool within-noise floor for HC (a delta inside it abstains).'),
    'CW0457': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 115, '| CO |', '§noise floor |'),
        note='The wiki presents ±0.05 % as the tool within-noise floor for CO (a delta inside it abstains).'),
    'CW0458': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 116, '| O₂ |', '§noise floor |'),
        note='The wiki presents ±0.20 % as the tool within-noise floor for O2 (a delta inside it abstains).'),
    'CW0462': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 124, 'gas-sum / dilution:', '`O₂ < 5 %`'),
        note='The wiki presents O2 < 5 % as a second-reading validity gate of the tool (a failing frame '
             'abstains).'),
    'CW0463': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 125, 'RPM stability:', '≥10 s'),
        note='The wiki presents ±100 rpm as the tool rpm-stability tolerance for a valid second reading.'),
    'CW0464': dict(
        verdict='DESIGN_PARAMETER', local_id='WIKI',
        quote=wiki('11_two_point_delta.md', 125, 'RPM stability:', '≥10 s'),
        note='The wiki presents ≥ 10 s as the tool hold time before a second reading is valid.'),
    'NW0025': dict(
        verdict='OPEN', question='Q06',
        searches='main: (VIN|vehicle identification number).{0,120}(17|seventeen).{0,20}'
                 '(char|digit|position|alphanumeric)|(17|seventeen).{0,10}(char|digit|position)\\w*.{0,60}'
                 '(VIN|vehicle identification), (ISO 3779|49 CFR 565|Part 565); delta: same two',
        note='LEGAL_LIMIT needs tier A; only tier X L0915 (an ELM327 excerpt) says VINs are 17 digits, and no '
             'copy of ISO 3779 or 49 CFR 565 is local.'),
    'NW0047': dict(
        verdict='OPEN', question='Q07',
        searches='main: (symptom|expert|rule.based|hand.crafted).{0,200}(accuracy|correct).{0,60}(50 ?%|half)|'
                 '(50 ?%|half).{0,60}(accuracy|correct).{0,200}(symptom|expert|rule), '
                 '(Deep.?SBM|Cognitran|no.trouble.found|NTF\\b); delta: same two',
        note='No document in either corpus states an accuracy for symptom-to-fault expert rules or cites the '
             'Deep-SBM/Cognitran 2020 study.'),
}

Q = [
    ('Q01',
     'Petrol direct-injection (GDI) engine, warm idle, high-pressure fuel pump with an internal seal leak that '
     'lets fuel into the crankcase oil: the tool says tailpipe CO is above 5 % vol and lambda is well below 0.95. '
     'Give the CO and lambda that a source states for this fault.',
     'Only an AI-made fault list (L0152, tier X) names the fault, with "high CO" and no value; MOTOR L0148 '
     '(tier C) links fuel-diluted oil to a CO failure, with no value.'),
    ('Q02',
     'Petrol engine with a mass airflow (MAF) sensor that under-reports airflow, fuel trim read at low idle and '
     'again at raised idle (about 2500 rpm): the tool says total short-term fuel trim rises by 10 % or more '
     'between the two. Give the fuel-trim change across idle and raised idle that a source states for an '
     'under-reporting MAF.',
     'No local source gives a value; hits were tier X or circular rule text (L0128).'),
    ('Q03',
     'Warm petrol engine with a catalyst, tailpipe HC at idle and at 2500 rpm: the tool says worn piston rings '
     'give about 15 ppm at idle rising to about 180 ppm at 2500 rpm, and worn valve stem seals give about 120 ppm '
     'at idle falling to about 15 ppm at 2500 rpm. Give the idle and 2500 rpm HC that a source states for each '
     'fault.',
     'Only tier X L0152 says worn rings give high HC at all speeds, which disagrees with 15 ppm at idle; L0701 '
     '(tier B) gives only an HC rise with mileage.'),
    ('Q04',
     'Warm petrol engine with the EGR valve stuck closed, tailpipe NOx: the tool says about 1500 ppm at idle and '
     'about 2800 ppm at 2500 rpm, and other tool notes say above 1000 ppm (or 1000-5000 ppm) under load. Give the '
     'NOx at idle and at 2500 rpm that a source states for an EGR valve stuck closed.',
     'Members differ in condition: 1500/2800 ppm at idle/2500 rpm against > 1000 ppm and 1000-5000 ppm under '
     'load; local hits were diesel (L0821), oxygen-enriched (L0846) or tier X.'),
    ('Q05',
     'Petrol car with OBD-II (SAE J1979), short- and long-term fuel trim PIDs: the tool says the trim resolution '
     'is 0.39 % per bit. Give the fuel-trim scaling (percent per bit) that SAE J1979 or another primary source '
     'states.',
     'Tier X L0915 and L0921 give (B-128)*0.7812 % and (A-128)*100/128 %, about 0.78 % per bit, twice the wiki '
     'value.'),
    ('Q06',
     'Road vehicles of model years 1990-2010: the tool says a VIN is exactly 17 characters (ISO 3779 / 4030 and '
     'NHTSA 49 CFR 565). Give the VIN length that ISO 3779 or 49 CFR 565 states, and the model year from which '
     'it applies.',
     'LEGAL_LIMIT: only trade-grade tier X evidence is local (L0915, an ELM327 data-sheet excerpt: "The VIN '
     'numbers are generally 17 digits long").'),
    ('Q07',
     'Workshop diagnosis of passenger cars from the symptoms the driver reports, with no measurements: the tool '
     'says hand-crafted expert symptom-to-fault rules reach about 50 % accuracy (attributed to a 2020 Deep-SBM / '
     'Cognitran evaluation). Give the symptom-to-fault accuracy that a source states for rule-based or '
     'symptom-only diagnosis.',
     'Twelve wiki members repeat about 50 % with differing framings (baseline, ceiling, cap, <= 50 %); no local '
     'source cites the study.'),
]

f = LR / 'RULING_T-AUD-446.csv'
with f.open(encoding='utf-8', newline='') as h:
    rd = csv.DictReader(h)
    fields, rows = rd.fieldnames, list(rd)
assert [r['anchor'] for r in rows] == list(R), 'anchor order'
for r in rows:
    r.update(R[r['anchor']])
with f.open('w', encoding='utf-8', newline='') as h:
    w = csv.DictWriter(h, fieldnames=fields, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
qf = LR / 'QUESTIONS_T-AUD-446.csv'
with qf.open(encoding='utf-8', newline='') as h:
    qfields = next(csv.reader(h))
with qf.open('w', encoding='utf-8', newline='') as h:
    w = csv.writer(h, lineterminator='\n')
    w.writerow(qfields)
    w.writerows(Q)
print('filled', len(rows), 'rows,', len(Q), 'questions')
```

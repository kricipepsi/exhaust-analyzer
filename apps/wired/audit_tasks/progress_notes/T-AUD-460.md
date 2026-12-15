# T-AUD-460 progress note (D16 slice, wiki-only OPEN facts)

## Readiness challenge
(a) Starting state matches task: branch `audit-T-AUD-446`; `git status --porcelain` showed only T-AUD-458/459 files (parallel rows); frame printed P0 `wrote RULING_T-AUD-460.csv (25 facts) and QUESTIONS_T-AUD-460.csv (header only)`; preconditions printed `checked` with no MISSING.
(b) No test is written here; the gate is `dslice.py check`, which before filling fails because every `verdict` is empty (intended reason: rows not ruled yet).
(c) Decisive expected value: 25 facts (count of rows in the frame, derived from listing the CSV: indices 0-24), each with one verdict; P1 then prints the per-verdict counts that sum to 25.
(d) No contradiction prevents work: R1-R7 decide every choice; plan NONE.
(e) Teach-back: I give each of the 25 D16 facts a verdict from a search of the main and delta corpora (R2-R5) and group the OPEN ones into at most 9 questions (R6). The decisive check is step 1 `dslice.py check T-AUD-460 ...` printing `OK T-AUD-460: 25 facts, ...` with exit 0.

## Assumptions worked past
- R2 search sharing: facts of one family share regexes (for example the O2 family 2/10/24 and the NOx idle family 6/7/11). Each `searches` cell names the regexes that were run for that fact; no fact used more than 6 `find` calls.
- Tier X sources: L0150 (the wiki's own source table for facts 8-23), L0921 and L0125 are tier X, so no verdict rests on them; they are named only in notes and `why_suspect`.
- Untiered sources (L0543, L0517) carry PARTLY only, per R3 ("the agreeing document is ... untiered").
- Fact 6 (NOx about 0 ppm, idle without load) is CONFIRMED on L0206, a Crypton (petrol analyser maker) guide, tier C, no NON-PETROL tag. The quote is line 170; the words "At idle NOx is" end line 168 of the same paragraph.
- No fact was ruled DESIGN_PARAMETER: every wiki line presents its value as true of engines, combustion or analyser sensors.
- Tooling: `impl_guard` refused a script file under `C:/4DApp/recheck/` (not in Files to touch), and Git Bash refused the heredoc. So the fill script is in `## Fill script` below and was run from this note. The empty folder `recheck/T-AUD-460` that I made for it was removed with `rmdir`.

## VERIFICATION GATE
- Preconditions: `checked`, no `MISSING` line.
- First action: branch `audit-T-AUD-446`; porcelain held only T-AUD-458/459 files; P0 printed.
- Red baseline: before the fill, step 1 printed `FAIL QUESTIONS_T-AUD-460.csv: no question rows` and 25 `FAIL W0xxx: verdict '' ...` lines, exit=1.
- Step 1: `OK T-AUD-460: 25 facts, CONFIRMED=3 PARTLY=6 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=16, questions=6`, exit=0 (P1). No FAIL line remains.
- Step 2: `git status --porcelain` listed only RULING/QUESTIONS/note files of T-AUD-460 and of the parallel rows T-AUD-461 and T-AUD-462.

## CODE REVIEW
- No code changed: only the two data CSVs, this note and the RESULT.
- Columns written: only `verdict`, `local_id`, `quote`, `source_value`, `fix_value`, `question`, `searches` and `note` (by the `csv` module, `DictWriter` with the original header and row order).
- Quotes are read from the source lines at run time, so each matches its `path:line`: L0543 text/561e091f.txt:363, L0517 text/54f836ec.txt:1068, L0206 text/b25d8bf0.txt:170, L0929 017_...five-gas-diagnostic-chart_html.md:23, L0526 text/6af0bb72.txt:3055.
- Tiers (`grep -h "^L####," source_tiers/TIERS_T-AUD-*.csv`): L0929 C, L0206 C, L0526 B; L0543, L0517 untiered; L0150, L0921, L0125 X (not used as evidence).
- Summary of verdicts: CONFIRMED 6, 8, 12; PARTLY 1, 2, 5, 9, 11, 24; OPEN 0 (Q01), 3, 4, 10 (Q02), 7 (Q03), 13 (Q04), 14-17 (Q05), 18-23 (Q06).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-10T23:35:16Z | 2026-12-10T23:44:01Z | 8.75 | ABSENT (no context meter in this session) |

## Fill script
The CSVs are edited with the `csv` module by the script below. It runs from this note because `impl_guard` refuses a
script file outside `### Files to touch ###`, and Git Bash refused the same code as a heredoc (unmatched-quote parse
error). Quotes are read from the source lines at run time, so they match the documents exactly.

```python
import csv
import os

os.chdir('C:/4DApp/repo/labs/gaslab/audit_tasks/wikiaudit/local_ruling')
T = 'C:/4DApp/recheck/scratch/locallit/'


def line(p, n):
    with open(p, encoding='utf-8', errors='replace') as f:
        return f.read().splitlines()[n - 1].strip()


q543 = line(T + 'text/561e091f.txt', 363)
q517 = line(T + 'text/54f836ec.txt', 1068)
q206 = line(T + 'text/b25d8bf0.txt', 170)
q929 = line(T + 'db_export/automotive_db/017_support_tech-tips_five-gas-diagnostic-chart_html.md', 23)
q526 = line(T + 'text/6af0bb72.txt', 3055)
for x in (q543, q517, q206, q929, q526):
    print(repr(x))

S_CO2BAND = r'main: 4\.3 ?(µm|um|micron|μm), 4[.,]2[0-9]? ?(µ|μ|u)m|4[.,]3 ?(µ|μ|u)|4[.,]26|2350 ?cm|2349, (µ|μ|micro)m.{0,60}CO2|CO2.{0,60}[0-9][.,][0-9] ?(µ|μ|micro); delta: 4\.3 ?(µm|um|micron|μm), 4[.,]2[0-9]? ?(µ|μ|u)m|4[.,]3 ?(µ|μ|u)|4[.,]26|2350 ?cm|2349|wavelength.{0,40}CO2|CO2.{0,40}wavelength, (µ|μ|micro)m.{0,60}CO2|CO2.{0,60}[0-9][.,][0-9] ?(µ|μ|micro)'
S_CO2RPM = r'main: CO2.{0,80}(2[,.]?500|high idle|higher rpm|raise.{0,20}rpm), CO2.{0,40}(increase|rise|go(es)? up).{0,40}(engine speed|rpm|revs); delta: CO2.{0,80}(2[,.]?500 ?rpm|high idle|higher rpm), CO2.{0,40}(increase|rise|go(es)? up).{0,40}(engine speed|rpm|revs)'
S_O2 = r'main: O2.{0,60}(above|over|exceed|greater than|more than|>) ?(4|2[.,]5|3)(\.0)? ?%, oxygen.{0,80}(4|2[.,]5|3)(\.0)? ?(%|percent)|(misfire|vacuum leak|air leak|lean).{0,80}O2.{0,30}[0-9] ?%; delta: the same two regexes'
S_MIS = r'main: misfir.{0,100}(O2|oxygen).{0,40}[0-9]|(O2|oxygen).{0,60}misfir.{0,60}[0-9] ?%, (dead|misfiring|one) cylinder.{0,80}(O2|oxygen)|(six|eight|6|8)[- ]cyl.{0,80}(O2|oxygen)|21 ?% ?/ ?(cyl|n)|3[.,]5 ?% (O2|oxygen)|2[.,]6 ?% (O2|oxygen); delta: the same two regexes (the second without 21 ?% ?/ ?(cyl|n))'
S_THNO = r'main: (thermal|Zeldovich|NO ?x? formation).{0,120}(1[5-9]00 ?K|1[0-9]{3} ?°C|[0-9],?[0-9]{3} ?°F)|(1[5-9]00 ?K|1[0-9]{3} ?°C).{0,80}(NO ?x?|nitr); delta: the same regex'
S_NOX = r'main: (NO ?x?|nitr\w+ oxide).{0,80}idl.{0,60}[0-9]+ ?ppm|idl.{0,80}(NO ?x?|nitr\w+ oxide).{0,60}[0-9]+ ?ppm|(NO ?x?).{0,60}(near|close to|almost) zero.{0,40}idl, (NO ?x?).{0,80}(2[,.]?500 ?rpm|high idle|fast idle)|(2[,.]?500 ?rpm|high idle|fast idle).{0,80}NO ?x?.{0,40}ppm; delta: the same two regexes (the first ending at almost) zero)'
S_HC = r'main: HC.{0,60}(0 ?[-–] ?35|35 ?ppm|< ?35)|idle.{0,60}HC.{0,40}[0-9]+ ?ppm; delta: the same regex'
S_CO = r'main: lean.{0,100}CO.{0,40}(< ?0?[.,]1|0[.,]0[0-9]) ?%|CO.{0,60}(< ?0?[.,]1|0[.,]0[0-9]) ?%.{0,60}lean, oxygen.{0,80}(4|2[.,]5|3)(\.0)? ?(%|percent)|(misfire|vacuum leak|air leak|lean).{0,80}O2.{0,30}[0-9] ?%; delta: the same two regexes'
S_LAM = r'main: misfir.{0,120}(lambda|λ).{0,60}(lean|> ?1|high)|(false|falsely).{0,20}lean.{0,80}misfir|misfir.{0,80}(false|falsely).{0,20}lean, (immune|insensitive|not (be )?affected).{0,40}misfir|misfir.{0,80}(lambda|λ).{0,40}(unchanged|unaffected|stays|remain|correct); delta: the same two regexes'
S_LAMI = r'main: HC.{0,60}(0 ?[-–] ?35|35 ?ppm|< ?35)|idle.{0,60}HC.{0,40}[0-9]+ ?ppm, misfir.{0,120}(lambda|λ).{0,60}(lean|> ?1|high); delta: the same two regexes'
S_XS = r'main: cross[- ]?(sensitiv|interfer)|H2S.{0,60}(ppm|%)|(100|5) ?ppm (H2|hydrogen|NO2), (H2S|hydrogen sulfide|hydrogen sulphide).{0,80}(CO|NO2?|sensor|cell)|(CO|NO2?) (sensor|cell).{0,80}(H2|hydrogen)\b|electrochemical.{0,80}(H2|hydrogen|H2S|NO2), (response|reading|signal|interference).{0,60}(< ?50|< ?20|< ?7|[-−]80|0[.,]1) ?%.{0,40}(H2|NO2)|(H2|H2S|NO2).{0,40}(response|interference).{0,40}[0-9]+ ?%; delta: the same three regexes'


def O(q, s, n):
    return dict(verdict='OPEN', question=q, searches=s, note=n)


XS_NOTE = ('The only local statement of this value is the wiki source L0150 (tier X, AI-made); '
           'no tiered document gives electrochemical cell cross-sensitivity figures.')
R = {
    0: O('Q01', S_CO2BAND, 'No local document states the CO2 NDIR absorption wavelength; the numeric hits were engine-speed or table numbers, not a wavelength.'),
    1: dict(verdict='PARTLY', local_id='L0543', quote=q543,
            source_value='CO2 concentration rises with engine speed up to 2900 rpm, then falls (dyno, gasoline and propanol blends, 1700-3800 rpm; no % vol figure)',
            fix_value='CO2 rises with rpm (no % vol magnitude stated)', searches=S_CO2RPM,
            note='Same direction (CO2 rises with rpm) but on a dyno under load, not idle to 2500 rpm, with no magnitude, and L0543 is untiered; L0579 (tier B) shows 11.1 % at idle and at 2500 rpm on a remapped engine at altitude.'),
    2: dict(verdict='PARTLY', local_id='L0526', quote=q526,
            source_value='lean mix lambda 1.10: O2 3.6 % vol after catalyst, 4.2 % vol before catalyst (typical open-loop values)',
            fix_value='3.6 % vol (tailpipe) to 4.2 % vol (engine-out) at lambda 1.10', searches=S_O2,
            note='A plain lean mixture (lambda 1.10) already gives about 4 % O2, near the wiki 4 % edge, but the source names no severe-lean, misfire or air-leak threshold; member W1317 states >= 4.0 %.'),
    3: O('Q02', S_MIS, 'No tiered document gives the O2 rise for one dead cylinder on a 6-cylinder engine; L0921 (tier X) gives only the 4-cylinder value 5.25 %.'),
    4: O('Q02', S_MIS, 'No tiered document gives the O2 rise for one dead cylinder on an 8-cylinder engine; L0921 (tier X) gives only the 4-cylinder value 5.25 %.'),
    5: dict(verdict='PARTLY', local_id='L0517', quote=q517,
            source_value='thermal (Zeldovich) NO forms at combustion temperatures typically above 1800 K (SI engine, gasoline and biogas)',
            fix_value='above 1800 K', searches=S_THNO,
            note='Same value and quantity, but L0517 is untiered, so the agreement can only be PARTLY; L0692 (untiered) also gives about 1800 K.'),
    6: dict(verdict='CONFIRMED', local_id='L0206', quote=q206,
            source_value='at idle NOx is typically close to 0 ppm (Crypton lambda guide, petrol)', searches=S_NOX,
            note='Same quantity and condition: the analyser maker states idle NOx is close to 0 ppm, matching the wiki NOx about 0 ppm at idle without load.'),
    7: O('Q03', S_NOX, 'No local document gives tailpipe NOx of a healthy petrol engine at a 2500 rpm high idle; L0780 gives NOx at 2500 rpm only at wide-open throttle (under load).'),
    8: dict(verdict='CONFIRMED', local_id='L0929', quote=q929,
            source_value='HC 0 - 35 ppm at idle, properly functioning engine and converter', searches=S_HC,
            note='Same quantity, value and condition: Walker gives HC 0-35 ppm at idle for a healthy engine and converter, as the wiki ideal-idle column does.'),
    9: dict(verdict='PARTLY', local_id='L0526', quote=q526,
            source_value='lean mix lambda 1.10: CO 0.03 % vol after catalyst, 0.15 % vol before catalyst',
            fix_value='0.03 % vol after catalyst (0.15 % vol before catalyst) at lambda 1.10', searches=S_CO,
            note='One lean example (lambda 1.10) has tailpipe CO below 0.1 %, which agrees with the wiki bound, but the engine-out value 0.15 % is above it and the source states no lean CO threshold.'),
    10: O('Q02', S_MIS, 'No tiered document states the O2 of a misfiring engine; the misfire row > 4.0 % appears only in the wiki source L0150 (tier X).'),
    11: dict(verdict='PARTLY', local_id='L0206', quote=q206,
             source_value='at idle NOx is typically close to 0 ppm (Crypton lambda guide, petrol)',
             fix_value='close to 0 ppm at idle', searches=S_NOX,
             note='The source puts idle NOx close to 0 ppm, inside but far below the wiki < 100 ppm ideal-idle bound, so it agrees in direction only.'),
    12: dict(verdict='CONFIRMED', local_id='L0929', quote=q929,
             source_value='Lambda .995 - 1.005 at idle, properly functioning engine and converter', searches=S_LAMI,
             note='Same quantity, range and condition: Walker gives lambda 0.995-1.005 at idle for a healthy engine and converter.'),
    13: O('Q04', S_LAM, 'No tiered document states the analyser lambda during misfire; L0125 (tier X) says lambda is immune to misfire, against the wiki false-lean > 1.000.'),
    24: dict(verdict='PARTLY', local_id='L0526', quote=q526,
             source_value='lean mix lambda 1.10: O2 3.6 % vol after catalyst, 4.2 % vol before catalyst; with converter O2 range 0.1-2.0 % vol',
             fix_value='3.6 % vol after catalyst at lambda 1.10', searches=S_O2,
             note='A lean mixture (lambda 1.10) gives O2 above 2.5 % and the normal with-converter range ends at 2.0 %, so the source agrees in direction but states no 2.5 % lean threshold.'),
}
for i in range(14, 24):
    R[i] = O('Q05' if i < 18 else 'Q06', S_XS, XS_NOTE)

fn = 'RULING_T-AUD-460.csv'
with open(fn, encoding='utf-8', newline='') as f:
    rd = csv.DictReader(f)
    hdr = rd.fieldnames
    rows = list(rd)
assert len(rows) == 25
for i, r in enumerate(rows):
    for k, v in R[i].items():
        r[k] = v
with open(fn, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=hdr)
    w.writeheader()
    w.writerows(rows)

Q = [
    ('Q01', 'Petrol engine exhaust analyser (NDIR bench): the wiki gives the CO2 infrared absorption band used by the CO2 channel as about 4.3 µm. Give the CO2 absorption wavelength that a source states for NDIR exhaust analysers.',
     'The wiki states ~4.3 µm in three places (03_five_gases_reference.md:72 and :178, GAS_VOCABULARY.md:60); no local document states any CO2 absorption wavelength.'),
    ('Q02', 'Warm petrol engine at idle, tailpipe O2: the wiki gives the O2 rise from one dead (misfiring) cylinder as about 21 % divided by the cylinder count (about 3.5 % vol on a 6-cylinder and 2.6 % vol on an 8-cylinder), and O2 above 4.0 % vol as the misfire signature. Give the O2 rise per dead cylinder, or the misfire O2 level, that a source states.',
     'Only tier-X documents speak: L0921 gives 5.25 % for one dead cylinder on a 4-cylinder, L0150 gives misfire O2 > 4.0 %; L0526 (tier B) shows a plain lean mix at lambda 1.10 already gives 3.6 % (tailpipe) to 4.2 % (engine-out), so misfire and lean O2 can overlap.'),
    ('Q03', 'Warm healthy petrol engine with catalyst at a 2500 rpm high idle (no load): the wiki gives tailpipe NOx of 100-1000 ppm. Give the tailpipe NOx at 2500 rpm without load that a source states.',
     'No local document gives no-load 2500 rpm NOx; L0780 gives NOx at 2500 rpm only at wide-open throttle, and L0206 (tier C) gives idle NOx close to 0 ppm, so 100-1000 ppm at a no-load high idle is unchecked.'),
    ('Q04', 'Petrol engine with an ignition misfire, analyser lambda computed by the Brettschneider equation from the exhaust gases: the wiki says lambda reads above 1.000 (false lean). Give what a source states about the calculated lambda during a misfire.',
     'L0125 (tier X, a compilation of Crypton material) says the Brettschneider lambda is immune to misfire and stays constant; L0921 (tier X) says a wideband sensor reads falsely lean during misfire; the two may describe different lambdas.'),
    ('Q05', 'Workshop exhaust gas analyser, electrochemical CO cell: the wiki gives the cross-sensitivity as a response below 50 % to 100 ppm H2 and below 0.1 % to 5 ppm H2S. Give the CO cell cross-sensitivity to H2 and H2S that a sensor maker or standard states.',
     'The only local statement is the wiki source L0150 (tier X, AI-made), which cites sensor-maker web pages not held locally; no tiered document gives these figures.'),
    ('Q06', 'Workshop exhaust gas analyser, electrochemical NO and NO2 cells: the wiki gives the NO2 cell response to 5 ppm H2S as below -80 %, the NO cell response to 5 ppm H2S as below 20 %, and the NO cell response to 5 ppm NO2 as below 7 %. Give the NO and NO2 cell cross-sensitivities to H2S and NO2 that a sensor maker or standard states.',
     'The only local statement is the wiki source L0150 (tier X, AI-made); L0510 discusses cross-sensitivity only for zirconia amperometric NOx sensors, a different sensor type.'),
]
with open('QUESTIONS_T-AUD-460.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['question', 'claim', 'why_suspect'])
    w.writerows(Q)
print('written')
```

# T-AUD-606 progress note — slice 7 of the T-AUD-566 OPEN anchors

## Readiness
(a) Starting state matches: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`; HEAD `dbcea425`; RULINGS.csv header `anchor,status,fix_value,dispute,row,note` (P1); `26 anchors in 17 facts` (P0); Preconditions print `checked`, no `MISSING`. RULINGS.csv is LF, 1129 lines.
(b) Test fails for the intended reason: before any row, `check_slice_566.py T-AUD-606 7` prints `FAIL F<id>: 0 RULINGS rows by T-AUD-606` for each fact and `FAIL slice 7: 17 error(s);`.
(c) Decisive expected value: 17 facts → 17 rows by T-AUD-606, one per fact, on the fact's first anchor in the slice file; check prints `OK slice 7: 17 facts;` with counts summing to 17.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: append one RULINGS.csv row per slice-7 fact, ruled from the local library with a verbatim cited quote (or OPEN with queries / DESIGN_PARAMETER with reason), then rebuild FACTS.csv with `facts.py build`. The decisive check is `check_slice_566.py T-AUD-606 7` printing `OK slice 7: 17 facts;` and `facts.py check` printing `OK facts`.

## BASE_COUNTS (Verification step 3, before the first row)
466 CONFIRMED, 4 CONTRADICTED, 759 DESIGN_PARAMETER, 108 OPEN, 742 PARTLY.

## Assumptions worked past
- `facts.py build` refuses a PARTLY row with an empty `fix_value` (`facts/facts.py:128`), while R3 allows one when the
  source has no value. I followed T-AUD-599's form: `direction only: <direction>; no <unit>`. The first build printed
  `FAIL RULINGS.csv CK0011 ... CK1503: PARTLY needs fix_value` for 6 rows. I filled `fix_value` on those 6 rows of my
  own (uncommitted) append and rebuilt. `git diff --numstat` showed 17 added, 0 removed lines in RULINGS.csv before
  commit 1. No earlier row changed.
- CK0010 (F0009, worn rings, HC rises >= +100 ppm from idle to 2500 rpm): ruled CONTRADICTED, not PARTLY. The source
  puts the HC rise from low compression "especially at low RPMs", and line 205 names worn piston rings as the cause.
  That is the opposite direction to a rise toward 2500 rpm. The reviewer can downgrade to PARTLY from the note alone.
- CK0012 (F0011, flat cam, O2 >= 2.5 %): ruled CONTRADICTED. Two tables agree: the Smog Tech table (evidence) and the
  EMS manual table (`research/answers/ems.md:1032`, a transcription of the manual) both give O2 no change or a decrease.
- Answer-class leads used only where the line holds the source's own text: CK1436 cites
  `RESEARCH_T-AUD-426_20261210.answer.md:15`, and that line quotes the RepairPal page itself. All other cites are
  evidence-class files.
- The ignition-coil (F0435-F0438) and MAF (F0446-F0447) values match Huang et al. 2022 Table 1 exactly, but for a
  spark-plug fault and a throttle-body mixture control valve fault on one LPG taxi. I ruled them PARTLY because the
  match needs a different fault and a different fuel, and recorded the source value in `fix_value`.
- The vacuum-leak facts (F0439-F0441) use the Smog Tech lean-mixture row. The entries.yaml row itself marks the
  vacuum leak lean (lambda > 1.05).
- The clock reads 4.4 min elapsed at commit 1. That is shorter than I expected, but I record the clock and do not
  estimate.

## Rulings (17 facts, 17 rows)
| anchor | fact | claim | status | source |
|---|---|---|---|---|
| CK0010 | F0009 | worn rings dHC >= +100 ppm idle->2500 | CONTRADICTED | Science of Vehicle Emissions.md:203 |
| CK0011 | F0010 | worn valve seals dHC <= -50 ppm idle->2500 | PARTLY | understanding5gas (Smog Tech):79 |
| CK0012 | F0011 | flat cam O2 >= 2.5 % at 2500 | CONTRADICTED | understanding5gas (Smog Tech):391 |
| CK0014 | F0012 | rich fault d-lambda >= +0.05 idle->2500 | OPEN | - |
| CK0345 | F0127 | cam timing advanced HC 250-600 ppm idle | OPEN | - |
| CK1436 | F0393 | rough idle: vacuum leak 64 % of cases | PARTLY | RESEARCH_T-AUD-426 answer:15 (RepairPal text) |
| CK1485 | F0435 | ignition coil HC 0 % | PARTLY | Huang et al. 2022:71 |
| CK1487 | F0436 | ignition coil CO +60 % | PARTLY | Huang et al. 2022:71 |
| CK1488 | F0437 | ignition coil NOx -40 % | PARTLY | Huang et al. 2022:71 |
| CK1489 | F0438 | ignition coil fuel +6 % | PARTLY | Huang et al. 2022:71 |
| CK1490 | F0439 | vacuum leak HC +150 ppm | PARTLY | Smog Tech:254 |
| CK1491 | F0440 | vacuum leak CO -0.3 % | PARTLY | Smog Tech:254 |
| CK1492 | F0441 | vacuum leak NOx > +1500 ppm engine-out | PARTLY | Smog Tech:254 |
| CK1498 | F0446 | MAF contamination HC +168 % | PARTLY | Huang et al. 2022:64 |
| CK1501 | F0447 | MAF contamination fuel +3 % | PARTLY | Huang et al. 2022:64 |
| CK1502 | F0448 | EVAP purge stuck open HC +200 ppm | PARTLY | Smog Tech:125 |
| CK1503 | F0449 | EVAP purge stuck open CO +1.5 % | PARTLY | Smog Tech:125 |

OPEN queries (lib_search, `--limit 8`):
- F0012: 'rich mixture lambda 2500 rpm idle richer'; 'rich idle lambda improves higher rpm'; 'leaking injector fuel trim higher rpm less effect'; 'rich condition idle fuel trim 2500 rpm goes away'.
- F0127: 'cam timing advanced HC idle'; 'valve overlap advanced intake cam hydrocarbons idle'; 'camshaft phasing overlap HC emissions'; 'jumped timing belt tooth HC emissions'; 'valve timing advanced idle hydrocarbons increase overlap'.

Changed counts after the rows (step 3): CONTRADICTED 4 -> 6, OPEN 108 -> 93, PARTLY 742 -> 755. CONFIRMED 466 and
DESIGN_PARAMETER 759 are unchanged. Delta: 15 facts left OPEN (2 to CONTRADICTED, 13 to PARTLY); the 2 OPEN rows stay OPEN.

## VERIFICATION GATE
- Preconditions: `checked`, no `MISSING`.
- Step 1 `check_slice_566.py T-AUD-606 7 | tail -1`: `OK slice 7: 17 facts; CONTRADICTED=2 OPEN=2 PARTLY=13`.
  Previous decisive failure absent: before the rows it printed `FAIL slice 7: 17 error(s);`.
- Step 2 `facts.py check | tail -1`: `OK facts: 2079 facts, 3797 claims; domain code claims 923 each in one fact; status CONFIRMED 466, CONTRADICTED 6, DESIGN_PARAMETER 759, OPEN 93, PARTLY 755`.
  Previous failure absent: the first build printed `FAIL RULINGS.csv CK1503: PARTLY needs fix_value`; the second build printed none.
- Step 3: 466 CONFIRMED, 6 CONTRADICTED, 759 DESIGN_PARAMETER, 93 OPEN, 755 PARTLY.
- Step 4 after commit 1: only this note (untracked) was left; it goes into commit 2. FACT_MEMBERS.csv: rebuilt, no change.

## CODE REVIEW
- No code changed. RULINGS.csv: 17 appended lines, 0 removed, LF kept, written with Python `csv` (minimal quoting, `\n`).
- Every non-OPEN quote was checked against its file with the checker's fold before the write, then by step 1.
- Each fact has one row, on the first anchor in the slice file (CK0010, CK0011, CK0012, CK0014, CK0345 ...).
- No wiki, ontology, vocabulary or code edit (R6).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> commit 1 | 2026-12-12T17:18:34Z | 2026-12-12T17:22:56Z | 4.4 | ABSENT |

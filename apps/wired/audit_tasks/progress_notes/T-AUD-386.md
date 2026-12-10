# T-AUD-386 progress note — source tiers, slice T-AUD-386 (18 documents)

## Baseline
- `git -C repo status --short --branch`: `## audit-T-AUD-358`, clean.
- Preconditions: `checked`, no `MISSING` line.
- First action: `git status --porcelain` printed nothing; build printed `wrote TIERS_T-AUD-386.csv: 18 documents` (P0), exit 0.

## Readiness
- (a) Starting state matches the task: branch `audit-T-AUD-358`, clean tree, P0 printed verbatim by the First action.
- (b) The check fails for the intended reason before the fill: the frame has empty `tier`, `reason`, `evidence` for all 18 rows (shown by `cat TIERS_T-AUD-386.csv` after the build).
- (c) Expected decisive value, derived from reading each document against R2: 18 documents = A 0, B 6, C 7, D 1, X 4. Step 1 must print `OK T-AUD-386: 18 documents, ` with those counts.
- (d) No contradiction or missing decision: R2 decides each row; the agent-memory ruling covers L0913, L0915, L0917, L0921.
- (e) Teach-back: fill tier, reason and one verbatim evidence line for each of the 18 frame rows with the `csv` module, without touching the frame columns. The decisive check is `tiers.py check T-AUD-386` printing P1 with exit 0, and `git status --porcelain` showing only the three Files-to-touch paths.

## Assumptions worked past
- L0933 (`021_exhaust-emissions.md`) is not an agent-memory note: its name lacks the `automotive-` prefix, its id is outside L0913-L0928, and the text is an AJ6 Engineering web page with a contact line. Ruled C.
- L0960 (`052_Magneti_20Marelli_201AP.md`) is a chapter of an aftermarket workshop manual ("Chapter 11 / Magneti Marelli 1AP") with no publisher, author, copyright or URL anywhere in the text (`grep -i "haynes|copyright|©|autodata|publish|isbn"` found nothing). It is not named as an OEM document, so not A; no named publisher, so not B or C. Ruled D (written by a person, no publisher, no URL).
- L0941 (Interro, web.archive mirror) names its publisher only through the `interro.com` URL in the header and links. R2 lists a publisher URL as a C sign. Ruled C.
- For the db_export documents, the evidence line may be the header `source:` line; `tiers.py` reads the whole file, so it counts as document text.

## Rulings
| local_id | tier | sign |
|---|---|---|
| L0921 | X | agent-memory knowledge base (`memory_search`, `memory/automotive/`) |
| L0929 | C | Walker Exhaust tech-tips page, publisher URL |
| L0913 | X | agent-memory note, "Compiled from 51 source documents" |
| L0915 | X | agent-memory note, "Compiled from 46 source documents" |
| L0206 | C | Crypton Diagnostic Equipment analyser guide |
| L0933 | C | AJ6 Engineering page, publisher contact line |
| L0945 | C | Walker Exhaust tech-tips page (v2 export), publisher URL |
| L0897 | B | Mazzoleni et al. 2004, Transportation Research Part D (Elsevier) |
| L0917 | X | agent-memory note, "Compiled from 184 source documents" |
| L0960 | D | workshop-manual chapter, no publisher or URL |
| L0857 | B | Küçüksarıyıldız 2026, Int. J. Engineering Research and Development |
| L0860 | B | Hamada et al. 2022, IJAME |
| L0862 | B | Akunov 2024, IJAME |
| L0878 | B | Silva et al. 2006, Energy Conversion and Management (Elsevier) |
| L0935 | C | Automotive Test Solutions knowledge-base article |
| L0941 | C | Interro gas-analyser tech page (archived) |
| L0873 | B | Heck & Farrauto 2001, Applied Catalysis A (Elsevier) |
| L0951 | C | MVW Autotechniek training page |

## VERIFICATION GATE
- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I tiers.py check T-AUD-386` printed `OK T-AUD-386: 18 documents, A=0 B=6 C=7 D=1 X=4`, exit 0. This matches P1 and the counts derived in readiness (c). The previous failure (empty tier, reason and evidence in the frame) is gone: the check accepts all 18 rows, with every evidence line found verbatim.
- Step 2: `git status --porcelain` before the commit listed only `apps/wired/audit_tasks/progress_notes/T-AUD-386.md` and `labs/gaslab/audit_tasks/wikiaudit/source_tiers/TIERS_T-AUD-386.csv`. The RESULT is the third Files-to-touch path and is written after this step.

## CODE REVIEW
- No code changed. The fill script lives outside the clone (`C:/4DApp/recheck/t386/fill.py`). It edits only `tier`, `reason` and `evidence` with `csv.DictReader`/`DictWriter`, and it asserts the 18 local_ids before it writes. `tiers.py check` confirms the frame columns and row order did not change.
- Git warned at `git add` that the CSV has CRLF line ends (the csv module default) and that git will store LF. The check passes on the file as written.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| First action to finish | 2026-12-10T11:48:29Z | 2026-12-10T11:50:34Z | 2.1 | ABSENT |

The minutes come from `date -u +%FT%TZ` at First action and at the finish line, computed with python. The value is shorter than the work seems to need, but it is the measured value. Context percentage is ABSENT because the session shows no meter.

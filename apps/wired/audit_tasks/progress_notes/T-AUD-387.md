# T-AUD-387 progress note: source tiers, slice T-AUD-387 (18 documents)

Branch `audit-T-AUD-358` (the task names it; no `fix/` branch). Plan: NONE.

## Baseline

- `git -C repo status --short --branch` -> `## audit-T-AUD-358`, no other line (clean).
- Preconditions command -> `checked`, no `MISSING` line.
- First action: `git status --porcelain` printed nothing, then `wrote TIERS_T-AUD-387.csv: 18 documents` (P0), exit 0.

## Readiness

(a) Starting state matches the task: clean tree on `audit-T-AUD-358`, and the build printed P0 with 18 rows in the slice order.
(b) The test fails for the intended reason: before the fill, the frame has empty `tier`, `reason` and `evidence`, so `check` must fail on each row (the tier is not in A-D/X and the reason is too short).
(c) Independent expected value: from reading the documents, 1 C (Crypton sheet), 10 B (thesis and 9 journal/conference papers), 1 D (Chapter3), 6 X (agent-memory notes). So P1 = `OK T-AUD-387: 18 documents, A=0 B=10 C=1 D=1 X=6`.
(d) No contradiction or missing decision prevents the work. R2 decides every row. The two judgement rows are under Assumptions.
(e) Teach-back: fill `tier`, `reason` and a verbatim `evidence` line for each of the 18 rows of `TIERS_T-AUD-387.csv` with the `csv` module, and do not touch the frame. The decisive check is `tiers.py check T-AUD-387`, which must print P1 with exit 0.

## Assumptions worked past

- L0861 (Ohio State PhD dissertation): R2 has no row for a thesis. A university dissertation with a named author and an approval committee is closest to B (an academic work with named authors and an academic publisher). C (trade) and D (no publisher) do not fit. Ruled B.
- L0200 (AFR.pdf): the `origin` lead in LOCAL_SOURCES.csv says "publisher not named". But the OCR text ends with the site footer `Crypton Diagnostic Equipment Home` (Crypton is an analyser maker), so a publisher is named in the document. R2 says the lead is not proof. D needs "no named publisher", so D does not fit. Ruled C. If the reviewer reads the footer as not enough to count as a masthead, the row changes to D.
- L0956 (046_Chapter3.md): the path is under `memory\` but the file is not a `0NN_automotive-<topic>` compilation. It is one human-written book chapter (page mark `3-3`) with `source: unknown` and no author, publisher or URL. Ruled D, not X: I saw no AI sign and no project name.
- The six `0NN_automotive-<topic>.md` rows (L0916, L0918, L0919, L0920, L0923, L0924) are inside L0913-L0928 and are X by the Cowork ruling. These files have no markdown heading, so the evidence is the `*Compiled from N source documents*` line, which shows that each file is a compilation.

## Reading

R5: I read the first 30-60 lines and the last 10-25 lines of each paper text, which decided every paper (masthead, journal line or publisher line). I read the whole of AFR (66 lines) and Chapter3 (140 lines). For the notes, I read the 8-line header and the first bullets, and grepped the compilation line.

## Red check (readiness b, run)

`tiers.py check T-AUD-387` on the unfilled frame -> `FAIL L0200: tier '' not one of A B C D X` (and the reason and evidence fails for each row), exit 1.

## Fill

`C:/4DApp/recheck/T-AUD-387/fill.py` (outside the clone) reads and writes the CSV with `csv.DictReader`/`DictWriter`. It asserts that the local_id set is unchanged and sets only `tier`, `reason` and `evidence`. Note: the six X reasons contain the literal text `memory\ db_path` (Python kept the backslash; the run printed a harmless SyntaxWarning).

## VERIFICATION GATE

| step | command | expected | got | verdict |
|---|---|---|---|---|
| 1 | `timeout -k 5 120 $PY -I tiers.py check T-AUD-387` | P1, exit 0 | `OK T-AUD-387: 18 documents, A=0 B=10 C=1 D=1 X=6`, exit 0 (before and after commit) | PASS |
| 2 | `git status --porcelain` | only Files-to-touch paths | before commit: the CSV and this note (`??`); after the commit of the CSV: only this note, and later the RESULT | PASS |

The previous decisive failure is absent: no `FAIL` line, so the frame and row order are unchanged and every evidence line is found verbatim.
P1 equals the expected value I derived before the fill (readiness c).

## CODE REVIEW

No code changed (data row). Self-review of the data: 18/18 rows filled. Each tier follows R2. Each reason names the sign that the evidence line shows (journal or conference masthead for B, the Crypton footer for C, `db_title`/no publisher for D, the `Compiled from N source documents` line for X). Frame columns are untouched (check passes the frame comparison). Line endings are CRLF, as `build` wrote them (csv default). Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action -> finish | 2026-12-10T11:51:53Z | 2026-12-10T11:54:01Z | 3 (128 s, from `date -u +%s` difference) | ABSENT (no context meter in this session) |

Tripwire: 50 min stop rule, not reached.

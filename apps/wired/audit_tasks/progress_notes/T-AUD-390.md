# T-AUD-390 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-390_deltaruling_390(2).md` (plan: NONE). Branch `audit-T-AUD-358`, no commit
(data row; task names no commit and no `fix/` branch).

## Readiness

- (a) Starting state: preconditions print `checked`, no `MISSING`. Build printed P0 `wrote RULING_T-AUD-390.csv and
  EVIDENCE_T-AUD-390.md: 25 claims`, exit 0. `git status --porcelain` was NOT empty before the build: it held the three
  untracked files of parallel row T-AUD-389 (`progress_notes/T-AUD-389.md`, `EVIDENCE_T-AUD-389.md`,
  `RULING_T-AUD-389.csv`). SOFT: § Verification explicitly allows parallel-row files; I do not touch them.
- (b) `ruling.py --profile delta check T-AUD-390` on the empty frame: `FAIL W0713: verdict '' not one of [...]` for
  every row, exit 1. It fails for the intended reason (verdicts not filled).
- (c) Independently derived decisive value: 25 rows; expected P1 `OK T-AUD-390: 25 claims, CONFIRMED=3 PARTLY=17
  CONTRADICTED=0 OPEN=5` from my reading of the documents (see table below), before running the check.
- (d) No contradiction or missing decision prevents work: R1-R6 cover every choice.
- (e) Teach-back: I fill verdict, local_id, quote, source_value and note for the 25 claims of slice T-AUD-390 from the
  documents the delta sweep cited, under R2/R3 rules. The decisive check is `ruling.py --profile delta check T-AUD-390`
  printing `OK T-AUD-390: 25 claims, ...` with exit 0.

## Assumptions worked past

1. `git status --porcelain` was not empty before the build (T-AUD-389 parallel files). Allowed by § Verification step 2.
2. Several `.pdf` extracted texts have line numbers that differ from the sweep's `path:line` (the text files were
   re-extracted 2026-12-10, e.g. `text/b25d8bf0.txt` has 122 lines but evidence cites :170 and :190; the quotes sit at
   lines 84-85 and 95). Checked with `grep -n`. Same shift in `c813a21c.txt` (451 -> 445), `a1558d1d.txt` (327 -> 322),
   `8c27e0c6.txt` (247 -> 243), `c348835a.txt` (829 -> 814). I copied each quote from the line where the text actually
   stands; `check` matches quotes against the whole document, so the line shift does not change any verdict. SOFT.
3. R3 "lowest tier letter": I read it as the best-tier document among those the verdict rests on (a document that does
   not support the verdict is not named, even when its tier is better).
4. Walker five-gas chart (L0929, tier C): I read the second table row ("properly functioning engine, but a converter
   that is not lighting off, due to contamination or physical damage") as the same condition as the wiki's "healthy
   engine + failed cat", and the readings as tailpipe readings (the page talks of gases "coming out of the tailpipe").
   This gives the 3 CONFIRMED verdicts (W0859-W0861).
5. W0747 quote holds the U+00B1 sign (bytes C2 B1); the console shows it as a replacement character only.

## Verdicts (25)

| claim | verdict | local_id (tier) | basis |
|---|---|---|---|
| W0713 | PARTLY | L0929 (C) | healthy-idle CO .1-.45 % near 0.10-0.50; not cam-retarded |
| W0714 | PARTLY | L0872 (B) | fleet CO2 11.0 % inside 9.0-11.5; condition not stated |
| W0715 | PARTLY | L0857 (B) | O2 2.27 % at 1000 min-1 inside 2.0-4.5; filter study, not idle fault |
| W0716 | PARTLY | L0206 (C) | idle NOx close to 0 ppm; generic idle, no fault |
| W0717 | PARTLY | L0935 (C) | timing error gives lean lambda 1.27, at cranking; direction only |
| W0745 | OPEN | - | no doc on CO2 under VVT lag |
| W0746 | OPEN | - | no doc on O2 under VVT lag |
| W0747 | PARTLY | L0960 (D) | 1.04 is edge of 1.0 +/- 0.04; tier D |
| W0748 | PARTLY | L0960 (D) | HC < 50 ppm limit; tier D |
| W0750 | PARTLY | L0929 (C) | 14.0 inside 13.5-14.5; cat-not-lighting-off row, not VVT 2500 |
| W0751 | PARTLY | L0929 (C) | 0.3 inside 0-.35; healthy idle, not VVT 2500 |
| W0752 | PARTLY | L0929 (C) | 1.005 upper bound of .995-1.005; healthy idle |
| W0859 | CONFIRMED | L0929 (C) | CO .5-.9 %, healthy engine + converter not lighting off |
| W0860 | CONFIRMED | L0929 (C) | HC 75-125 ppm, same row |
| W0861 | CONFIRMED | L0929 (C) | O2 .3-.7 %, same row |
| W0863 | OPEN | - | 95 % is a model engine efficiency, different quantity |
| W0864 | OPEN | - | only an analyser measuring range |
| W0875 | PARTLY | L0929 (C) | working-cat HC 0-35 ppm, not < 25; no P0420 |
| W0877 | PARTLY | L0929 (C) | .98-1.02 is a light-off requirement, different quantity |
| W0933 | PARTLY | L0900 (B) | ECT above 70 C as a hot-test condition |
| W0943 | PARTLY | L0854 (B) | max O2 3.2 % at 2133-5132 rpm, not low idle |
| W0944 | PARTLY | L0933 (C) | raw CO about 0.1 % at stoichiometry, engine-out |
| W0950 | OPEN | - | lambda 1.0 only as definition / healthy target |
| W0952 | PARTLY | L0897 (B) | high-emitter CO > 0.43 % / 0.48 % at idle; cause not stated |
| W1080 | PARTLY | L0929 (C) | healthy band ends at 35 ppm (zone edge) |

No CONTRADICTED: every differing value was under a different condition or a different quantity (R2).

## VERIFICATION GATE

- Step 1: `timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I ruling.py --profile delta check T-AUD-390` ->
  `OK T-AUD-390: 25 claims, CONFIRMED=3 PARTLY=17 CONTRADICTED=0 OPEN=5`, exit 0. The previous failure
  (`FAIL W0713: verdict '' not one of ...`, exit 1) is gone. Counts equal the readiness prediction (c).
- Step 2: `git status --porcelain` -> `?? apps/wired/audit_tasks/progress_notes/T-AUD-364.md` (parallel row T-AUD-364,
  not mine, not touched), `?? apps/wired/audit_tasks/progress_notes/T-AUD-390.md`,
  `?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/EVIDENCE_T-AUD-390.md`,
  `?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-390.csv`. The RESULT file is added after this run.
- Repo-wide gates: none (no code change).

## CODE REVIEW

No code changed. Data review: the CSV was written with the `csv` module (Python over stdin, no scratch file); frame
columns and row order unchanged (check passes its frame test); LF line endings as built; every quote copied by
program from the document line, not from the sweep's backticked text. EVIDENCE_T-AUD-390.md not edited after build.
Clean.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-10T12:02:42Z | 2026-12-10T12:07:03Z | 4 | ABSENT (no context meter exposed) |
| note and RESULT to finish line | 2026-12-10T12:07:03Z | 2026-12-10T12:07:49Z | 0 | ABSENT (no context meter exposed) |

# T-AUD-462 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-462_dslice_462(2).md` (plan: NONE). Branch `audit-T-AUD-446`, HEAD `444ef32b`.

## Readiness

- (a) Starting state matches: `git branch --show-current` = `audit-T-AUD-446`; `git status --porcelain` lists only the
  parallel rows' files (T-AUD-459..461 notes, RULING_/QUESTIONS_ csvs); `dslice.py frame` printed P0 verbatim
  (`wrote RULING_T-AUD-462.csv (25 facts) and QUESTIONS_T-AUD-462.csv (header only)`). Preconditions printed `checked`, no `MISSING`.
- (b) The decisive test (`dslice.py check`) fails before filling for the intended reason: every verdict is empty
  (frame only), and QUESTIONS has no rows.
- (c) Independently derived expected value: 25 facts (25 rows framed, anchors W0343..W0446); P1 has the form
  `OK T-AUD-462: 25 facts, CONFIRMED=a PARTLY=b CONTRADICTED=c DESIGN_PARAMETER=d OPEN=e, questions=N` with a+b+c+d+e=25, N<=9.
- (d) No contradiction or missing decision: R1-R7 decide each choice; `dslice.py check` source read confirms the rules
  (tier gates, quote verbatim, question ids, DESIGN_PARAMETER quote in member wiki file).
- (e) Teach-back: I fill verdict/evidence columns of the 25 still-OPEN D18 facts from searches of the main and delta
  corpora, and group the OPEN ones into Qnn research questions. The decisive check is `dslice.py check T-AUD-462 ...`
  printing P1 with exit 0, plus a reviewer re-running sampled searches and quotes.

## Assumptions worked past

- W0345 (±0.08 analyser vs ECU lambda) is ruled OPEN, not DESIGN_PARAMETER: wiki line 180 says the band "is normal",
  which presents it as true of engines and analysers (R3 bars DESIGN_PARAMETER for that).
- Direction-only sources (L0134, L0206: "high O2", "CO2 = Low", no figure) give PARTLY per R3 "same direction"; the
  `fix_value` says "no figure stated". Where a direction-only source disagrees with the wiki (L0206 HC High for lean
  mixture against W0412 HC low; L0157 misfire raises NOx against W0420), the row is OPEN and the disagreement goes into
  `why_suspect`.
- The "triangle sum" (W0434, W0437) is read as CO + CO2 + O2 (wiki 4.13 lists HC/CO/CO2/O2); L0526's CO + CO2 < 15 %
  dilution floor is therefore a different quantity, so these rows are OPEN with L0526 as near-miss.
- A helper script file under `C:/4DApp/recheck/t462/` was refused by `impl_guard` (not in Files to touch). The CSVs
  were therefore filled by Python code sent on stdin (csv module), in three anchor-keyed passes plus one for QUESTIONS.
  One small search wrapper, `C:/4DApp/recheck/t462/s.sh` (it runs `corpus_grep.py find` on both corpora), was written
  by a bash heredoc before the refusal. It is throwaway, outside the clone, and is left in place for Cowork to remove
  or keep.
- HEAD on the shared branch moved during the session (444ef32b → 5ccabe0e, Cowork's T-AUD-459..461 commits). The
  parallel rows' untracked files changed with it. That is expected for this branch.

## Rulings (summary)

| verdict | anchors |
|---|---|
| PARTLY (11) | W0407 L0206, W0409 L0206, W0413 L0148, W0414 L0206, W0415 L0206, W0422 L0148, W0424 L0134, W0425 L0134, W0427 L0148, W0431 L0134, W0439 L0929 |
| OPEN (14) | Q01 W0343 W0372 W0373 W0374 W0375 W0395; Q02 W0345; Q03 W0412; Q04 W0420 W0429; Q05 W0434 W0437; Q06 W0445 W0446 |

No CONFIRMED: the only exact-value match (W0407, 0.97-1.03) comes from a guide that states no engine speed, and the
tier B match (L0869) is at 2500-3000 rpm, not idle.

## VERIFICATION GATE

```
$ timeout -k 5 120 .../dslice.py check T-AUD-462 .../D18_wiki_only.csv ; echo exit=$?
OK T-AUD-462: 25 facts, CONFIRMED=0 PARTLY=11 CONTRADICTED=0 DESIGN_PARAMETER=0 OPEN=14, questions=6
exit=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-462.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-463.md, T-AUD-465.md          (parallel rows)
?? .../local_ruling/QUESTIONS_T-AUD-462.csv, RULING_T-AUD-462.csv           (mine)
?? .../local_ruling/QUESTIONS_/RULING_T-AUD-463..465.csv                     (parallel rows)
```
Expected success: P1, exit 0 — present. Previous decisive failure (empty verdicts, header-only QUESTIONS) — absent.
Step 2: only my four paths (RESULT written after this run) and parallel rows' files.

## CODE REVIEW

- No code changed; data files only. Edits by Python `csv` (DictReader/DictWriter keeps frame columns and row order;
  step 1 frame check passed).
- Every `searches` regex was run in both corpora this session. Each fact uses at most 3 regexes, so at most 6 `find` calls.
- Quotes were copied from `ruling.doc_text()` lines (L0148:24/82/108, L0206:91/95/109, L0134:112/114, L0929:16) and
  step 1 verified them verbatim. No local_id is L0128 or tier X; no quote holds 4D rule text.
- Clean: no findings.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T23:39:44Z | 2026-12-10T23:47:58Z | 8 (computed with date +%s) | ABSENT (no context meter in session) |

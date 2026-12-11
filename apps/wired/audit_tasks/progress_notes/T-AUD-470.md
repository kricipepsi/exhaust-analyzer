# T-AUD-470 progress note

Slice D26 of the T-AUD-428 wiki-only OPEN backlog: 25 facts, ruled from the local literature.

## Readiness

- (a) Starting state: `git -C repo branch --show-current` = `audit-T-AUD-446`; HEAD `65d2d2ade6f455c476c526e61fa375cc7ab7d9cb`;
  `git status --porcelain` lists only the RULING_/QUESTIONS_/progress-note files of T-AUD-467..469 (parallel rows).
  Frame printed P0: `wrote RULING_T-AUD-470.csv (25 facts) and QUESTIONS_T-AUD-470.csv (header only)`. Preconditions: `checked`, no MISSING.
- (b) Step 1 fails before filling for the intended reason: `FAIL QUESTIONS_T-AUD-470.csv: no question rows` and
  `FAIL W1243: verdict '' not one of [...]` (exit 1).
- (c) Decisive expected value: 25 facts in the frame (counted from the printed rows 0..24), so step 1 must print
  `OK T-AUD-470: 25 facts, ...` with the five verdict counts summing to 25 and `questions=N`, N = distinct question ids of the OPEN rows (N <= 9).
- (d) No contradiction prevents implementation. R1-R7 decide each choice.
- (e) Teach-back: I fill verdict and evidence columns of the 25 framed facts from searches of both local corpora (R2-R5) and group
  the OPEN facts into at most 9 research questions (R6). The decisive check is `dslice.py check T-AUD-470 ...` printing P1 with exit 0.

## Assumptions worked past

- The six `high_idle_*` payload values (W1365-W1370, GAS_VOCABULARY.md:523-528) are field values inside the
  `GasLabPayload` jsonc block of §12. The frame marks them `illustrative payload`. I ruled them DESIGN_PARAMETER as
  "an example" (R3); no search is needed for that verdict (R2).
- Crypton's qualitative chart rows (L0124, tier C, petrol) state Low/High with no number and no engine state. I ruled a
  same-direction row PARTLY (R3: "same direction"), with `fix_value` = the qualitative value. W1544 (timing
  over-advanced CO2 13.0-16.0 %, "no change") disagrees in direction with L0124 "Low". It has no number and no stated
  condition, so it is not CONTRADICTED under R3. I ruled it PARTLY and flagged it in the note for review.
- HIGH_COMBUSTION_TEMP (W1518-W1520) rests on L0124's "hot running engine" row (thermostat/ECT fault), one cause of high
  combustion temperature; the condition difference is named in each note.
- The three idle-NOx rows (W1510, W1516, W1528) stay OPEN. The tier C near-misses (L0157, L0929) point toward higher
  NOx, the opposite of 0-100 ppm, and L0130 gives no number. They are listed in Q05 `why_suspect`.
- Tooling: a long Bash heredoc failed to parse (`unexpected EOF while looking for matching '`). impl_guard refused a
  throwaway script under `C:/4DApp/recheck/` (not in Files to touch). I split the csv-module edit into two smaller
  heredocs and wrote the inner `"` of the L0124 line-17 quote as `\x22`. The result is the same.
- The shared branch moved during the session: HEAD 65d2d2a at First action, 34b9086 before my commit (T-AUD-467/468
  commits by other rows). The T-AUD-467/468 untracked files left `git status`; T-AUD-471 files appeared.

## Searches

Both corpora were searched per fact group (regexes are in each row's `searches`). The decisive hits:
L0124:14/17/18 (Crypton fault chart, tier C), L0929:23-35 (Walker, tier C), L0157:197-202 (Toyota, tier C),
L0130:24 (Crypton NOx, tier C). Tier X hits (L0921, L0152, L0125, L0127, L0150) were not used as evidence. L0128 was
not used.

## VERIFICATION GATE

```
$ timeout -k 5 120 C:/4DApp/.venv/Scripts/python.exe -I C:/4DApp/recheck/scratch/dslice.py check T-AUD-470 C:/4DApp/external_research/backlog_20261210/D26_wiki_only.csv
OK T-AUD-470: 25 facts, CONFIRMED=0 PARTLY=10 CONTRADICTED=0 DESIGN_PARAMETER=6 OPEN=9, questions=5
exit 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-469.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-470.md
?? apps/wired/audit_tasks/progress_notes/T-AUD-471.md
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-469.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-470.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/QUESTIONS_T-AUD-471.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-469.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-470.csv
?? labs/gaslab/audit_tasks/wikiaudit/local_ruling/RULING_T-AUD-471.csv
```
Step 1: P1 is printed and the exit is 0 (the 5 verdict counts sum to 25). The earlier failure (`no question rows`,
`verdict ''`) is gone. Step 2: only my files and the files of the parallel rows T-AUD-469/471.

## CODE REVIEW

- No code changed. Both CSVs were edited with Python's `csv` module. The frame columns and row order are unchanged
  (step 1's frame comparison passed).
- Every non-OPEN, non-DESIGN_PARAMETER row rests on L0124 (tier C, petrol). It has no CONFIRMED or CONTRADICTED, so the
  tier A-C need is not engaged. PARTLY does not rest on tier X.
- The OPEN rows have empty `local_id`/`quote`/`source_value`/`fix_value`, and each names Q01-Q05. Each of the 5
  questions is used.
- Open review point: W1544 direction disagreement (see Assumptions).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to verification | 2026-12-10T23:57:54Z | 2026-12-11T00:05:30Z | 7.6 (456 s, computed with `date -d`) | ABSENT |
| first action to finish line | 2026-12-10T23:57:54Z | 2026-12-11T00:06:23Z | 8.5 (509 s, computed with `date -d`) | ABSENT |

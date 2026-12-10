# T-AUD-355 progress note

Task: `repo/apps/wired/audit_tasks/T-AUD-355_gaslab_wiki_w0126_355(1).md`. plan: NONE.

## Baseline (First action, 2026-12-10T00:15:30Z)

- `git status --porcelain`: empty. Branch `audit-T-AUD-355`. `BASE` = `ee7f815e`.
- `grep -n "^| EURO 2 |" labs/gaslab/wiki/02_combustion_foundations.md`: `141:| EURO 2 | 0.5 % | 1200 ppm | type-approval limits |` (= P0).
- Preconditions: `checked`, no `MISSING`.
- Step 2: `CLAIMS OK` for comlab (753/807), gaslab (188/191), rest (406/447), vinlab (122/122).
- Step 3: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 118, CONTRADICTED 1, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`.
- R3: `git grep -n "HC" -- labs/gaslab/gaslab | grep 1200`: no output. The P0 ceiling is not in code; no hand-back.
- W0126: `claims.csv:127` value `1200`, condition `2500 rpm, Euro 2`; `RULINGS.csv:77` `CONTRADICTED`, dispute `FIX`, row `T-AUD-319`.
- CSV line endings (`file`): claims.csv, RULINGS.csv, candidates.csv are LF (no CRLF reported).

## Readiness

(a) Starting state matches: clean tree, branch `audit-T-AUD-355`, BASE `ee7f815e`, line 141 is P0 (First action output above).
(b) The decisive test fails for the intended reason: step 1 prints the 1200 ppm type-approval line, not the R1 line.
(c) Independently derived expected value: line 141 must read `| EURO 2 | 0.5 % | 200 ppm | DVSA in-service, 2500-3000 rpm, first used 1/8/95–31/8/02 (S009 Table 1) |`; the RULINGS fix_value (`HC <= 200 ppm at 2500-3000 rpm ... 1/8/95 - 31/8/2002 (S009)`) agrees with it.
(d) No contradiction or missing decision prevents implementation.
(e) Teach-back: Replace wiki line 141 with the R1 line, commit it, then re-key the register (resync, claims.csv, RULINGS.csv W0126, facts build) and commit that. The decisive check is step 1 printing the R1 line at 141 while steps 2-3 still print four `CLAIMS OK` and `OK facts`, and step 4 prints nothing.

## Assumptions worked past

- Step 4 expects an empty `git status`, but the note and RESULT live in the repo and are not ignored (`git check-ignore` printed nothing). Precedent `22f592ef docs(T-AUD-354): progress note and result` commits them; I commit them as a third commit on the task branch.
- The FACTS.csv row F1498 keeps `W0126=CONTRADICTED` in its verdicts column. That text comes from `verdicts.csv`, which is not in my write scope. The ruled status column now reads `CONFIRMED`, `ruled T-AUD-355`. This matches the RULINGS note "Stale verdict".

## Work

1. R1: line 141 replaced with a byte-exact Python replace (one occurrence asserted). Commit `9bebdccc`.
2. R2 dry run: `CHANGED C0158 wiki/02_combustion_foundations.md:141->141 ...`, `RESYNC wiki base=ee7f815e moved 0 changed 1 gone 0 claims re-keyed 2 (dry run)`. One CHANGED line, no GONE line, as expected. `--apply` changed `candidates.csv` C0158 (hash `ab691f0399` -> `0b45e27818`, new text).
3. claims.csv and RULINGS.csv W0126 edited with `csv` (LF, QUOTE_MINIMAL). The script asserts first that a round-trip with no edits is byte-identical.
4. `facts.py build`: `CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`. Base: CONFIRMED 118, CONTRADICTED 1. FACT_MEMBERS.csv did not change. Commit `f6b4afaa`.

## VERIFICATION GATE

- Step 1: `141:| EURO 2 | 0.5 % | 200 ppm | DVSA in-service, 2500-3000 rpm, first used 1/8/95–31/8/02 (S009 Table 1) |`. This is the expected line at the P0 line number. §2.8 (lines 134-147) holds no `1200`.
- Step 2: `CLAIMS OK` for comlab 753/807, gaslab 188/191, rest 406/447, vinlab 122/122 (four lines, the same as the baseline).
- Step 3: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 119, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 267`.
- Step 4: before the docs commit, the only line was `?? apps/wired/audit_tasks/progress_notes/T-AUD-355.md`. After the docs commit it prints nothing (see the RESULT).
- Previous decisive failure absent: step 1 no longer prints `1200 ppm | type-approval limits`.
- `git diff ee7f815e -- labs/gaslab/wiki/`: the R1 line only (one `-` and one `+` line).

## CODE REVIEW

- No code changed. The diff is 1 wiki line plus 4 register lines: candidates C0158, claims W0126, RULINGS W0126 and FACTS F1498. Each is the change R1/R2 asks for. No other row changed.
- R3: `git grep -n "HC" -- labs/gaslab/gaslab | grep 1200` printed nothing, so there is no code member.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action to finish | 2026-12-10T00:15:30Z | 2026-12-10T00:17:00Z | 1 (90 s) | ABSENT (no context meter is exposed to the session) |

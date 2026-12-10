# T-AUD-347 — MAF per-displacement survey (CK0646, CK0447)

## Readiness challenge
(a) starting state matches task: `git status --porcelain` printed nothing; branch `audit-T-AUD-347` (HEAD `513279af`); `git grep` printed exactly the P0 lines (`lean_condition.json:121`, `sensor_fault.json:179`) and the P1 line (`ingestion.py:92 ... Field(gt=0, le=10.0)  # lld: §3.2`); Preconditions printed `checked` with no `MISSING`.
(b) test fails for intended reason: verification step 1 `grep -n "^## Q[1-6]" apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md` exits 2 with `No such file or directory` (the survey does not exist yet).
(c) independently derived decisive expected value compared with test: R1 names six questions Q1-Q6, so step 1 must print exactly six heading lines; Files to touch names three CREATE paths, so step 2 must print at most those three (two lines if git collapses the new `surveys/` folder to `?? apps/wired/audit_tasks/surveys/`).
(d) no contradiction or missing decision prevents implementation: R1-R4 fix the content, R3 forbids code edits, and the three writes are all in Files to touch.
(e) teach-back: I write a read-only survey note with sections `## Q1`-`## Q6` that traces engine displacement from its source to the COMLab `_Observation`, lists every `maf` consumer, counts MAF and displacement in the v7 corpus, and proposes a per-litre MAF gate with tests. The decisive check is step 1 printing six `## Q` headings and step 2 printing only the three Files-to-touch paths.

## Assumptions worked past
- The folder `repo/apps/wired/audit_tasks/surveys/` does not exist (`ls` → `No such file or directory`). The CREATE of the survey file creates it; no other file goes in it.
- No commit made: the task allows the three files "uncommitted, or none if you committed them" (Verification step 2) and no Deliverable asks for a commit. Cowork commits after acceptance.
- Q4 displacement is taken from `vinlab.decode(row["vin"])`, the same call `diagnose()` makes (`composition.py:175`), because the v7 CSV has no displacement column.
- Q5 factors 0.73 / 1.27 are derived from S019:112 "about 27% off"; the survey marks them a proposal needing a ruling, not a measured bound.

## Findings (summary; detail in the survey)
- No displacement reaches `_Observation`: `SessionMetadata`, `_build_metadata` and `_build_sanitized_payload` drop it; the wired request never sets `vehicle_dna`.
- `composition.py:753` (fallback) and `:536` (GASLab view) fabricate `2.0` L; the build must not pass that to the gate.
- v7: 314 rows; 207 carry freeze-frame `maf_gps`; 198 have both MAF and a decoded displacement > 0; 8 `VINDecodeError`, 1 decodes to 0.0.

## VERIFICATION GATE
```
$ grep -n "^## Q[1-6]" apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md
10:## Q1 Source
36:## Q2 Path
68:## Q3 Consumers
95:## Q4 Corpus
140:## Q5 Design
198:## Q6 Tests and register
step1 rc=0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-347.md
?? apps/wired/audit_tasks/surveys/
```
Step 1: six headings Q1-Q6 (expected six; previous failure `No such file or directory`, exit 2, is gone).
Step 2: only Files-to-touch paths (`surveys/` holds only `T-AUD-347_maf_displacement.md`); the RESULT adds a third `??` line under `results/`.

## CODE REVIEW
No code, rule, test or register file changed (R3). Review of the survey: every line citation in Q2/Q5 was re-checked with `grep -n` / `sed -n` after writing; four line numbers were corrected (`ingestion.py:147`, `composition.py:234-245`, `lab_pipeline_aggregator.py:551-557`, `:535-565`). No number in Q5 comes from outside S019/S020 or the repo. CLEAN.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-10T00:26:51Z | 2026-12-10T00:31:12Z | 4.3 | ABSENT (no context meter available in session) |

# T-AUD-759 progress note

## Baseline
- `git status --porcelain`: empty. Branch `audit-T-AUD-fixes-20261211`. `BASE` = `ef616265`.
- Preconditions: `checked`, no `MISSING` line.
- Verification step 1 (base):
  ```
  rows with wiki_shadow: 71 (dtclab 67)
  labs/dtclab/dtclab/schemas/freeze_frame.py:30 labs\dtclab\wiki\12_ranking_discriminator.md§12.1
  ```
- Verification step 2 (base): `comment-check-done` only.
- Shadow rows in the two target files (runpy over the probe, `rows` filtered by file): 26 of 71
  (freeze_frame.py lines 30-63 §12.1 x12, 67-73 §12.2 x7, 78-93 §12.3 x6; dtc_ingestion_gate.py:13 → `00_INDEX.md§3`).

## Readiness
- (a) Starting state matches: clean tree, named branch, sha `ef616265`, all four precondition paths present.
- (b) The probe fails for the intended reason: bare `§12.1` on freeze_frame.py:30 shadows to `12_ranking_discriminator.md§12.1` (F-D1-19).
- (c) Independently derived expected value: 71 − 26 = 45 (dtclab 67 − 26 = 41); the 26 is counted from the probe's own rows above, matching the task's 25 + 1.
- (d) No contradiction blocks: the section choice per line is not pinned; this is SOFT (a reviewer can re-map any line from the table below with no data loss) and is recorded under Assumptions.
- (e) Teach-back: rewrite the 26 bare `# wiki: §N` comments as `# wiki: <File>.md §N` naming a DTCLab wiki section that states the line's name or value, and add a numbered `Design parameters (no primary source)` section to `02_freeze_frame_validity.md` for lines no section covers. The decisive check is the probe's shadow count dropping 71 → 45 with freeze_frame.py:30 gone from line 2, with the comment-only diff check printing nothing.

## Citation map
| file:line | name | cited section | what that section states |
|---|---|---|---|
| freeze_frame.py:30 | calculated_load_pct | 02 §2.2 | "CLV (PID `$04`) is the percentage of peak available torque at current RPM"; 100% at WOT |
| :33 | engine_rpm | 02 §2.1 | mandated set: "engine speed" |
| :36 | coolant_temp_c | 02 §2.1 | "coolant temperature" |
| :39 | short_term_ft1 | 02 §2.1 | "STFT/LTFT" |
| :42 | long_term_ft1 | 02 §2.1 | "STFT/LTFT" |
| :45 | manifold_pressure_kpa | 02 §2.1 | "intake-manifold pressure" |
| :48 | vehicle_speed_kmh | 02 §2.1 | "vehicle speed" |
| :51 | ignition_advance_deg | 06 §6.2 | `ignition_advance_deg` table, ° BTDC, `< −10°` retard |
| :54 | intake_air_temp_c | 02 §2.5 (new) | no numbered section states it |
| :57 | maf_gps | 10 §10.4 | "MAF g/s" row |
| :60 | throttle_pos_pct | 03 §3.5 | `throttle_pos_pct < 80%` |
| :63 | fuel_system_status | 02 §2.1 | "open/closed-loop fuel-system status" |
| :67-73 | 7 extended PIDs | 02 §2.5 (new) | no section of the wiki names any of them |
| :78 | ff_open_loop_at_fault | 02 §2.4.1 | "Sets `ff_open_loop_at_fault`", `{OL, OL_FAULT}`; OL_DRIVE member → §2.5 row |
| :81 | ff_load_high_at_low_rpm | 02 §2.2 | "> 70% AND RPM < 1500 … Flag `ff_load_high_at_low_rpm`" |
| :84 | ff_ect_warmup | 02 §2.3 | "< 60°C … Flag `ff_ect_warmup`" |
| :87 | ff_iat_ect_biased | 02 §2.5 (new) | stated only in unnumbered "Graph relations" |
| :90 | ff_timing_retard_severe | 06 §6.2 | "`< −10°` Flag `ff_timing_retard_severe`" |
| :93 | ff_codes_cleared_invalidated | 01 §1.1 | "If `codes_cleared == true` … flag `ff_codes_cleared_invalidated`" |
| dtc_ingestion_gate.py:13 | _VALID_MODES | 01 §1.1 | Mode `$07`, `$03`, `$0A` in the lifecycle diagram |

## Assumptions worked past
- "States the name" accepts the quantity name in prose for §2.1 (e.g. "engine speed" for `engine_rpm`): §2.1 is the sourced (Denton §5.4.4) mandated-set section, so an R2 "no primary source" row for those fields would be false.
- The R2 section is numbered `## 2.5 Design parameters (no primary source)` so that the citation grammar (`§SECNUM`) can address it; placed after §2.4.4, before the unnumbered "Graph relations".
- `ff_open_loop_at_fault` cites §2.4.1 (states the flag name); the `OL_DRIVE` member, which no numbered section states, gets its own §2.5 row and is named in the comment's free text.
- The 12 PID hex codes (`$0C`, `$05` …) except `$04` are not stated anywhere in the wiki; the citations rest on the name, as R1 permits.

## Parallel row on the branch
- After the baseline, T-AUD-714 committed `06075cf0` (labs/comlab/docs/*) on the same branch, before this row's commit 1.
  Untracked `progress_notes/T-AUD-714.*` and `T-AUD-749.*` are theirs; left alone.
- So `BASE` for Verification step 2 and criterion 3 is the parent of this row's commits, `06075cf0`, not the First-action sha `ef616265`.

## VERIFICATION GATE
- Step 1: `rows with wiki_shadow: 45 (dtclab 41)` (base 71 / 67: −26 / −26). Line 2 now names
  `labs/dtclab/dtclab/schemas/vocabulary.py:3 …` (the next probe line); no `freeze_frame.py:30` line.
- Extra: `citations_named` rows in the two files: 27, all `FILE_OK` (26 new + pre-existing :96); every cited § heading exists in its file (27/27, via `wiki_citations.sections`).
- Step 2: `comment-check-done` only (run on `HEAD~1` after commit 1; commit 2 holds no `.py`).
- Step 3: `599 passed in 5.04s`, no failed/error. The task's base figure `594` is stale: the archived base `ef616265`
  copy under `C:/4DApp/recheck/T-AUD-759/` also gives `599 passed in 4.95s`.
- Step 4: no line for this row's code/wiki files after commit 1; only the parallel rows' untracked notes and this note.
- ruff check, ruff --select S, py_compile on both .py: clean.

## CODE REVIEW
- R1: 26 citations now `# wiki: <File>.md §N`; no bare `§` left (`grep -n "wiki: §"` on both files prints nothing).
- R2: new `## 2.5 Design parameters (no primary source)` in 02 with 10 rows (IAT, 7 extended PIDs, OL_DRIVE member, ff_iat_ect_biased); each file:line checked with `sed -n`.
- R3: step 2 empty; diff touches only text after `#`.
- R4: no test added.
- Wish (out of scope, for its own row): the `# ---- mandatory PIDs (§12.1)` section-banner comments and the class docstring in freeze_frame.py still carry bare `§12.x` (not `# wiki:` lines, so outside the 26).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement + verify | 2026-12-14T00:22:07Z | 2026-12-14T00:25:51Z | 3 | ABSENT (no context meter in this session) |

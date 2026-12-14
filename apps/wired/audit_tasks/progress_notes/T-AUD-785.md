# T-AUD-785 progress note — logic triage slice S4

## Readiness
- (a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, BASE `1c834772`, `grep -c '| S4 |'` = 25; Preconditions print `checked`, no MISSING. `git status --porcelain` shows only parallel row T-AUD-782 files (` M audit/logic_20261213/triage/S1.md`, `?? apps/wired/audit_tasks/progress_notes/T-AUD-782.md`), which the First action allows.
- (b) Verification step 1 fails for the intended reason: `FileNotFoundError: ... 'audit/logic_20261213/triage/S4.md'` (no S4 file yet).
- (c) Expected value derived independently: `grep -n '| S4 |' audit/LOGIC_BASELINE_20261213.md` lists 25 rows (lines 108-132), so the decisive line is `keys 25 rows 25 missing [] extra [] dupes 0`, which is the task's expected line.
- (d) No contradiction prevents work. One soft finding: T-AUD-678 D3 has no probe file (`ls audit/logic_20261213/probes/T-AUD-678` gives D1 D2 D4 D5; the area row says `UNREPRODUCED`), so R1 "run the probe once" cannot be applied to that key. Its probe column says `NOPROBE (UNREPRODUCED)`.
- (e) Teach-back: I create `audit/logic_20261213/triage/S4.md`, with one table row per S4 key. Each row has one disposition (FIX, TWIN or NOFIX) and the R1 probe result. The decisive check is Verification step 1, which must print `keys 25 rows 25 missing [] extra [] dupes 0`.

## Assumptions worked past
- T-AUD-678 D3: no probe exists. I record `NOPROBE` and do not write a probe, because R5 makes this row read-only.

## Baseline (Verification step 1 before the edit)
```
FileNotFoundError: [Errno 2] No such file or directory: 'audit/logic_20261213/triage/S4.md'
```

## Work
- Probes: ran all 25 S4 keys once with `$PY -X utf8 -B audit/logic_20261213/probes/T-AUD-<a>/<D>.py`. 24 print `REPRO`. T-AUD-678 D3 gives `can't open file ... D3.py` (rc 2): there is no probe.
- Read every area row in full and every cited source range (decoder.py 405-460, 564-572, 609-617, 895-912; switches.py 12-33; delta_engine.py 193-225, 310-330, 355-375, 470-485; power_loss_analytics.py 115-145, 205-222; response.py 122-131; schema_v2.py 236-250, 290-312; the cited rules in ecu_fault, cam_timing, overheating, sensor_fault, vacuum_leak and non_starter json; build_corpus.py 264-269, 314-322, 355-366; render_case_library.py 626-632, 714-716; ingestion.py 316-324, 424-437, 552-575; CHARTER.md 126-134).
- Cross-slice twins: grep of triage S1-S3 for S4 keys. S2 T-AUD-776 D4 lists T-AUD-776 D5 as its twin, so I made T-AUD-776 D5 `TWIN T-AUD-776 D4`. S3 calls T-AUD-678 D3 and D4 related, not twin, and S4 does the same.
- Result: 22 FIX, 3 TWIN (776 D5 -> S2 776 D4; 778 D2 and D3 -> 778 D1), 0 NOFIX. Commit 1 `cc6110bb`.

## Findings for Cowork
- Area row T-AUD-678 D3 cites `overlay/switches.py:103` for the year rule. The file has 33 lines, and the rule is at `:27` (`wc -l`, `grep -n 2001`).
- T-AUD-678 D3 has no probe. Its FIX row tells the fix row to write one first.

## VERIFICATION GATE
```
# Step 1
keys 25 rows 25 missing [] extra [] dupes 0
# Step 2 (git status --porcelain, before commit 2)
?? apps/wired/audit_tasks/progress_notes/T-AUD-785.md      <- this row, committed in commit 2
?? apps/wired/audit_tasks/progress_notes/T-AUD-787.md      <- parallel row T-AUD-787, left alone
```
- The previous decisive failure is gone: step 1 printed `FileNotFoundError ... triage/S4.md` at baseline, and now prints the expected line.
- Criterion 3: `git diff 1c834772 --stat` also lists T-AUD-782 paths (`PROGRESS.md`, `progress_notes/T-AUD-782.md`, `results/RESULT_T-AUD-782.md`, `triage/S1.md`), from parallel commits `add57f3f` and `54ce5999` that landed on the shared branch after BASE. This row's own commits touch only its three paths (`git show --stat cc6110bb`: `audit/logic_20261213/triage/S4.md` only).

## CODE REVIEW
- Docs only: no .py file changed, so ruff, pyright and pytest do not apply (NOT RUN, nothing to run them on).
- R5 read-only: no code, rule, area file, probe or baseline changed (the diff of `cc6110bb` is one created file).
- R4: no new domain number is proposed. Values named in rows are quoted from the repo with their citation (OBDLab `o2_normalizer.py:31-39` λ 1.05 lean zone, CHARTER B6 regex, rule descriptions' DTC lists). Rows that would need a new value say `needs research prompt`: 678 D3, 775 D4, 776 D6, 776 D7 (only if a weight changes), 776 D8, 777 D4 (only if later bounds are needed).
- R3: rows that touch two paths are a module plus its regenerated tracked artefact (777 D1, D2, D8) or a module plus the schema it must relax (774 D8). No row touches more than two modules.
- Column check: 25 rows, each with a disposition word and a probe result (REPRO or NOPROBE).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + read + probes + triage + commit 1 | 2026-12-14T11:50:55Z | 2026-12-14T11:55:42Z | 4 | ABSENT (no context meter in this session) |

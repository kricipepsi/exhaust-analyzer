# T-AUD-706 progress note — OBDLab wiki citations (F-D1-7, F-D1-8, F-D1-15, F-D1-16, F-D1-17 OBDLab part)

## Baseline

First action (`cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD`):
no status line; branch `audit-T-AUD-fixes-20261211`; BASE = `8f26aef1`.

Preconditions: `checked`, no `MISSING` line.

Verification steps 1-5 on BASE:

```
=== F-D1-7
labs/obdlab/obdlab/core/analytics_preconditions.py:38 §9 RESOLVED+VALUE_ABSENT 90=ABSENT
labs/obdlab/obdlab/core/analytics_preconditions.py:39 §9 RESOLVED+VALUE_ABSENT 90=ABSENT
REPRODUCES: 90 absent from §9
=== F-D1-8
labs/obdlab/obdlab/core/pid_ingestion_validator.py:27 3 RESOLVED+VALUE_ABSENT 1.05=ABSENT
REPRODUCES: 1.05 absent from §3
=== F-D1-15
labs/obdlab/obdlab/core/sensor_signal_translator.py:138 10 RESOLVED+VALUE_ABSENT 0.0=ABSENT
labs/obdlab/obdlab/core/sensor_signal_translator.py:146 10 RESOLVED+VALUE_ABSENT 0.0=ABSENT
labs/obdlab/obdlab/core/ve_engine.py:158 10.1 RESOLVED+VALUE_ABSENT 25.0=ABSENT
labs/obdlab/obdlab/core/ve_engine.py:196 10.1 RESOLVED+VALUE_ABSENT 25.0=ABSENT
labs/obdlab/obdlab/schemas/payload.py:81 6.4 AMBIGUOUS+VALUE_ABSENT 0.0=ABSENT;200.0=ABSENT
labs/obdlab/obdlab/schemas/payload.py:82 5,10 AMBIGUOUS+VALUE_ABSENT 0.0=ABSENT;200.0=ABSENT
labs/obdlab/obdlab/schemas/payload.py:113 3.1,5 AMBIGUOUS+VALUE_ABSENT 14.0=ABSENT;0=exact;18=exact
rows per group: {'obdlab/schemas/payload.py': 3, 'obdlab/core/ve_engine.py': 2, 'obdlab/core/sensor_signal_translator.py': 2}
REPRODUCES: VALUE_ABSENT x7
=== F-D1-16
labs/obdlab/obdlab/core/ve_engine.py:49 6.4 RESOLVED+VALUE_ABSENT 15.0=ABSENT
REPRODUCES: 15 absent from the cited §6.4
=== F-D1-17
labs/dtclab/dtclab/family_map.py:63 4 cam_timing=ABSENT
labs/dtclab/dtclab/family_map.py:65 4 ecu_fault=ABSENT
labs/dtclab/dtclab/family_map.py:66 4 ignition_fault=ABSENT
labs/dtclab/dtclab/family_map.py:67 4 mechanical_wear=ABSENT
labs/dtclab/dtclab/ranking.py:48 16 DEFINITIVE=ABSENT
labs/dtclab/dtclab/ranking.py:49 16 INDICATIVE=ABSENT
labs/dtclab/dtclab/ranking.py:50 16 MONITOR_WEAK=ABSENT
labs/dtclab/dtclab/ranking.py:51 16 MONITOR_PASS=ABSENT
labs/obdlab/obdlab/schemas/vocabulary.py:34 11 O2_CHANNEL_FAULT=ABSENT
labs/obdlab/obdlab/schemas/vocabulary.py:119 6.7 NO_FAULT=ABSENT
rows per group: {'obdlab/obdlab/schemas/vocabulary.py': 2, 'dtclab/dtclab/family_map.py': 8, 'dtclab/dtclab/ranking.py': 4}
REPRODUCES: 14 rows with str=ABSENT
```

## Per-line ruling (R1), from `labs/obdlab/wiki/OBDLab_KG_Wiki.md`

| line | value | wiki states it? | new comment |
|---|---|---|---|
| analytics_preconditions.py:38-39 | WOT 90 | no (§9 says "Throttle not at wide-open", no number; `grep -n "WOT\|wide-open"` gives :259, :399, :1171 only) | design parameter |
| pid_ingestion_validator.py:27 | 1.05 headroom | no (§3 has no RPM headroom; 1.05 in the wiki is only lambda) | design parameter |
| sensor_signal_translator.py:138, :146 | 0.0 VE sentinel | no (§10 has no sentinel) | design parameter |
| ve_engine.py:158, :196 | 25.0 °C IAT default | no (§10.1 states only `IAT + 273.15`) | §10.1 for the offset; 25.0 design parameter |
| ve_engine.py:49 | TFT 15 % | yes, §10.3 (wiki :451 `TFT > +15%`) | `OBDLab_KG_Wiki.md §10.3` |
| payload.py:81-82 | ve_pct 0..200 | no (§6.4 is the enum block only) | design parameter; :82 cites §10.1 for the meaning |
| payload.py:113 | default 14.0, bounds 0..18 | 0 and 18 yes (§3.1 table row), 14.0 no | `OBDLab_KG_Wiki.md §3.1` for bounds; 14.0 design parameter |
| vocabulary.py:34 | O2_CHANNEL_FAULT | no (no wiki or vocabulary `.md` names it: repo-wide `grep -rn O2_CHANNEL_FAULT --include=*.md` hits only audit notes) | design parameter |
| vocabulary.py:119 | NO_FAULT | no (§6.7 lists STUCK_LEAN..HEATER_FAULT only) | design parameter |

## Readiness

- (a) Starting state matches task: PASS — tree clean, branch `audit-T-AUD-fixes-20261211`, BASE `8f26aef1`, preconditions `checked`.
- (b) Test fails for intended reason: PASS — probes 1-5 print `REPRODUCES` with the cited value `ABSENT` from the cited section (above). No new pytest test: the edit is comment-only (R2), so no test can observe it; the probes are the acceptance tests (R3 governs only NEW tests, and none is added).
- (c) Independently derived decisive value: PASS — I read §10.3 (wiki :446-451) and it states `TFT > +15%`; §3.1 states control_module_voltage 0..18; §9, §3, §6.4, §6.7, §10, §10.1, §11 hold none of 90, 1.05, 0.0 sentinel, 25.0, 200, 14.0, O2_CHANNEL_FAULT, NO_FAULT. The scanner (`audit/scratch/D1/wiki_citations.py` `main`) checks values only for the bare `# wiki: §` population, so the named form and the design-parameter form both leave the probe population, and the probes print `NOT REPRODUCED`.
- (d) No contradiction or missing decision: PASS.
- (e) Teach-back: Each finding line now cites `OBDLab_KG_Wiki.md §<n>` that states its value (§10.3 for TFT 15 %, §3.1 for the 0..18 V bounds) or says `# design parameter, no wiki source (T-AUD-706)` with its rationale kept, with no code token changed. The decisive check is probes F-D1-7/8/16 `NOT REPRODUCED`, F-D1-15 no OBDLab row, F-D1-17 only DTCLab rows, and the comment-only diff filter printing nothing.

## Assumptions worked past

- A1: FINDINGS_BASELINE F-D1-7 cites `analytics_preconditions.py:37-38`; the lines are now 38-39 (probe output). The task cites no line number, so no stop.
- A2: R1 form for a named citation follows the existing precedent `# wiki: OBDLab_KG_Wiki.md §4.1` (`analytics_preconditions.py:35-36`).
- A3: Where one line carries a wiki-stated value and a design value (payload.py:113, ve_engine.py:158/:196), the comment cites the section for the stated part and says the design-parameter phrase for the rest.
- A4: Enum strings with no wiki source (O2_CHANNEL_FAULT, NO_FAULT) get the design-parameter phrase too, as R1 gives no other form.
- A5: `payload.py:81` also appears in `ve_engine.py:51-52` (`_VE_PCT_MIN/MAX`, cites §6.4). Not in any probe row or finding; left alone (difficulty 2: do not improve adjacent code).
- A6: Parallel rows T-AUD-737 and T-AUD-744 committed on this branch after BASE (`0dcca9e4`, `bcab8fef`, `8af840f2`, `bf9d8684`). None touches `labs/obdlab` (`git diff --stat 8f26aef1 HEAD -- labs/obdlab` was empty before my commit). Criterion 4 is read as "this row's commits list only its paths" (`git show --stat ba0240a3`). The literal `git diff 8f26aef1 --stat` also lists their 10 paths.
- A7: Step 6 base count. The task says `568 passed`; after the edit the suite gives `586 passed`. `git diff --stat 8f26aef1 -- labs/obdlab/tests` is empty and the edit is comment-only, so BASE also collects 586: the task's 568 is stale. (A `git archive` copy of BASE under `C:/4DApp/recheck/T-AUD-706-base/` collected 582 + 4 errors `No module named 'harness'`, because the copy lacks out-of-lab paths, so that count is not used.)

## VERIFICATION GATE

Run from `C:/4DApp/repo` after commit `ba0240a3` (the edits were identical before the commit).

| step | expected | got |
|---|---|---|
| 1 F-D1-7 | `NOT REPRODUCED` | `NOT REPRODUCED` (was `REPRODUCES: 90 absent from §9`) |
| 2 F-D1-8 | `NOT REPRODUCED` | `NOT REPRODUCED` (was `REPRODUCES: 1.05 absent from §3`) |
| 3 F-D1-15 | no VALUE_ABSENT row in an OBDLab file | `rows per group: {payload.py: 0, ve_engine.py: 0, sensor_signal_translator.py: 0}`, `NOT REPRODUCED` (was 7 rows) |
| 4 F-D1-16 | `NOT REPRODUCED` | `NOT REPRODUCED` (was `REPRODUCES: 15 absent from the cited §6.4`) |
| 5 F-D1-17 | no ABSENT row in `labs/obdlab/` | `obdlab/obdlab/schemas/vocabulary.py: 0`; 12 DTCLab rows remain (family_map 8, ranking 4: T-AUD-708) |
| 6 obdlab pytest | `passed`, no `failed`/`error` | `586 passed in 1.44s` |
| 7 `git status --porcelain` | nothing for this row's files after its commits | after commit 1: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-706.md` (committed in commit 2) |

Criterion 2 (`git diff 8f26aef1 -- labs/obdlab | grep '^[-+][^-+]' | grep -v '^[-+]\s*#' | grep -v '# '`): printed nothing.
`git diff -w -U0 8f26aef1 -- labs/obdlab`: 0 changed lines without `#`.

Task-end gate items: AST parse OK on the 6 files; `py -m ruff check` and `--select S`: `All checks passed!`; pyright 1.1.410: `0 errors, 0 warnings, 0 informations`.

## CODE REVIEW

- Each changed line in `git show ba0240a3` changes only the text after `#`, and the code tokens before it are byte-identical (criterion 2 and the `-w` check).
- Each finding line now says the value is a design parameter with no wiki source, or names the section that states it: §10.3 for TFT 15 % (wiki :451) and §3.1 for 0..18 V (wiki :117). The rationale text on each line is kept.
- No adjacent citation changed (A5). No test changed or added (comment-only). No wiki, register or probe edit.
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + baseline + edit + verify + commit 1 | 2026-12-13T23:52:19Z | 2026-12-13T23:56:55Z | 4.6 | ABSENT |
| note + RESULT + commit 2 | 2026-12-13T23:56:55Z | 2026-12-13T23:57:54Z | 1.0 | ABSENT |
| total | 2026-12-13T23:52:19Z | 2026-12-13T23:57:54Z | 5.6 | ABSENT |

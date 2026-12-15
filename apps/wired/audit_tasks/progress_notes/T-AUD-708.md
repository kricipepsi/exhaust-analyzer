# T-AUD-708 progress note — DTCLab ranking.py / family_map.py wiki citations

Task: `apps/wired/audit_tasks/T-AUD-708_dtclab_ranking_familymap_citations_708(1).md` (plan: NONE).

## Baseline (First action + Preconditions + Verification 1-4 on base)

```
$ cd C:/4DApp/repo && git status --porcelain && git branch --show-current && git rev-parse --short HEAD
audit-T-AUD-fixes-20261211
80cd2b40                      # BASE; git status: no lines
Preconditions: checked (no MISSING)
== 1 (F-D1-9)
labs/dtclab/dtclab/ranking.py:75 14.2 RESOLVED+VALUE_ABSENT 1.0=ABSENT
labs/dtclab/dtclab/ranking.py:76 14.2 RESOLVED+VALUE_ABSENT 0.7=ABSENT
labs/dtclab/dtclab/ranking.py:77 14.2 RESOLVED+VALUE_ABSENT 0.5=ABSENT
labs/dtclab/dtclab/ranking.py:166 14.2 RESOLVED+VALUE_ABSENT 1.0=ABSENT
REPRODUCES: 4 factor rows VALUE_ABSENT in §14.2
== 2 (F-D1-17, tail -12)
labs/dtclab/dtclab/family_map.py:61 4 catalyst_failure=ABSENT
... (family_map.py 62,63,65,66,67; ranking.py 48,49,50,51)
rows per group: {'obdlab/obdlab/schemas/vocabulary.py': 0, 'dtclab/dtclab/family_map.py': 8, 'dtclab/dtclab/ranking.py': 4}
REPRODUCES: 12 rows with str=ABSENT
== 3 (F-D1-19)
rows with wiki_shadow: 88 (dtclab 84)
== 4
comment-check-done
```

## Readiness

(a) Starting state matches: branch `audit-T-AUD-fixes-20261211`, clean tree, BASE `80cd2b40`, all 7 precondition paths present.
(b) The probes fail for the intended reason: the 4 §14.2 factor rows resolve to `labs/semantic/vocabul/DTC_VOCABULARY.md §14.2` (no factor there); the 12 str rows resolve to that file's §4/§16 (names absent); the 17 family_map.py rows all carry the shadow `labs/dtclab/wiki/00_INDEX.md§4` (dump: `C:/4DApp/recheck/T-AUD-708/dump.py`).
(c) Independently derived expected values: the 17 shadowed rows are all family_map.py (ranking.py rows have no shadow, per the dump), so step 3 goes 88 → 71 (dtclab 84 → 67); converting the 8 ranking.py rows and 17 family_map.py rows to the named form removes them from the bare-§ population, so step 1 prints `NOT REPRODUCED` and step 2 prints dtclab counts 0 and `NOT REPRODUCED` (obdlab is already 0).
(d) No contradiction or missing decision blocks implementation (the soft literal issues are under Assumptions).
(e) Teach-back: rewrite the in-scope `# wiki: §N` comments into `# wiki: <File>.md §N` citations that point at a DTCLab wiki section that states the name or value on the line, and add a `12.6 Design parameters (no primary source)` table for the ones the wiki does not state. The decisive check is the three probes (NOT REPRODUCED, dtclab 0, shadow −17) together with the comment-only diff check (step 4 prints only `comment-check-done`).

## Assumptions worked past

- Step 2 expects "no `dtclab/` key", but the probe always prints the three group keys (fixed `groups` tuple). Read as: the dtclab counts are 0.
- The Goal lists "MONITOR_WEAK, MONITOR_PASS and the family names" for the 12 F-D1-17 rows. The probe population is ranking.py:48-51 (DEFINITIVE, INDICATIVE, MONITOR_WEAK, MONITOR_PASS) plus family_map.py ×8. I fix all 12 rows of the probe.
- Section numbers: the chunk headings are `# 05 — …` and so on, so the D1 grammar (`HEAD_RE`) keys them as `05`, not `5`. The `Graph relations (explicit)` block that states each mapping has no number of its own, and the narrowest numbered section that holds it is the chunk (`§05`…`§09`). I cite `§05` and so on in the key form the grammar resolves.
- R2 section number: a new `## 12.6 Design parameters (no primary source)` after §12.5, so that `§12.6` resolves.
- The scope in ranking.py is the probe rows only: 48-51 and 75-77, 166. The other §14.2/§16 rows (67, 169, 174, 181, 183, 189-199, 364) are not changed (the "do not improve adjacent code" rule). They are recorded in the RESULT.
- The family_map.py module docstring ("every mapping cites DTC_VOCABULARY.md §4") is a string statement, not a comment, so R3 forbids the edit. It is left stale and recorded in the RESULT.
- The free-text notes after `—` (P-code ranges, "DESIGN §2", weights) are kept word for word. Only the citation head changes.
- Parallel rows on the same branch committed during this session: `2b373f73`, `8f3b0bc8`, `165f1606` (T-AUD-750/751) between BASE `80cd2b40` and my commit 1 `d597958b`, and `deca6bb3`, `2ec551a7` (T-AUD-750) after it. Because of that, my two commits are not adjacent. The literal step 4 (`git diff HEAD~2`) would cover another row's commit and miss my `.py` change (a false pass). Criterion 3 (`git diff $BASE --stat`) lists 16 files of three rows. I ran both on this row's own commit range, `d597958b~1..d597958b` (commit 2 holds no `.py` file). The literal form is recorded too. This was found after the first edit, so I recorded it here and not as a pre-edit blocker record.
- Step 5 base count: the task says `594 passed`. The suite gives `599 passed` and the diff touches no test (`git diff 80cd2b40 --stat -- labs/dtclab` lists only my 3 files), so the count of 594 in the spec is stale. The criterion ("passed, no failed or error") holds.
- `py_compile` (task-end gate 1) rewrote two git-ignored `.pyc` files in `labs/dtclab/dtclab/__pycache__/` (`.gitignore:2`). They are not in `git status`, and I left them in place.

## Mapping (citation → the statement in the section)

| file:line | new citation | statement in section |
|---|---|---|
| family_map.py:58 / 63 / 67 / 73 | `05_fuel_air_metering.md §05` | Graph relations: LEAN→lean_condition, VVT→cam_timing, INJECTOR→mechanical_wear, THERMAL→None |
| family_map.py:60 / 66 | `06_ignition_misfire.md §06` | MISFIRE→misfire, KNOCK→ignition_fault |
| family_map.py:61 / 71 / 72 | `07_catalyst_egr_evap.md §07` | CATALYST→catalyst_failure (GATED_BY has_catalyst), EGR→None, EVAP→None |
| family_map.py:75 | `08_forced_induction_gdi.md §08` | BOOST→None |
| family_map.py:69 | `09_gas_reverse_lookup.md §09` | POA→None |
| family_map.py:59 / 62 / 65 / 74 / 77 / 78; ranking.py:48-51, 75-77, 166 | `12_ranking_discriminator.md §12.6` | R2 table (new; no other wiki section states these) |

Checked by `C:/4DApp/recheck/T-AUD-708/check_named.py`. It resolves each named citation with the D1 `sections()` and checks the string, the number, the routing-tag name and the `None` mapping: 25 rows, `bad 0`.

## VERIFICATION GATE

```
$ (steps 1-3, 5 after commit 1, HEAD d597958b)
== 1  NOT REPRODUCED                                             (base: REPRODUCES 4 rows)
== 2  rows per group: {'obdlab/...vocabulary.py': 0, 'dtclab/dtclab/family_map.py': 0, 'dtclab/dtclab/ranking.py': 0}
      NOT REPRODUCED                                             (base: family_map 8, ranking 4)
== 3  rows with wiki_shadow: 71 (dtclab 67)                      (base: 88 (dtclab 84); -17)
== 4  (range d597958b~1..d597958b; 50 changed .py lines in)  -> comment-check-done only
== 5  599 passed in 4.99s                                        (no failed, no error)
== 6  git status --porcelain: only `?? apps/wired/audit_tasks/progress_notes/T-AUD-708.md` before commit 2
gate extras: py_compile OK; ruff OK; ruff --select S: 1 S105 on ranking.py:51 `MONITOR_PASS`, the same on base
(`git show 80cd2b40:… | ruff --stdin` → 1 error), so it pre-exists; pyright 0 errors; `from wired import diagnose` → import ok
```

## CODE REVIEW

- Every changed `.py` line differs only after `#`: the step 4 range check printed nothing over 50 lines.
- 25 citation heads were rewritten. Each note text after `—` is the same word for word. No docstring, statement or value changed.
- The wiki change is one new section, `## 12.6 Design parameters (no primary source)`, with 14 rows in the R2 columns. It goes after §12.5 and before `## Graph relations`. LF endings are kept.
- Not changed (out of scope, recorded in the RESULT): ranking.py:67, 169, 174, 181, 183, 189-199, 364 (bare §14.2/§14.3/§16), and the family_map.py module docstring.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → commit 1 + gates | 2026-12-14T00:11:36Z | 2026-12-14T00:16:45Z | 5 | ABSENT |

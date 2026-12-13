# Result

## Status
completed

## Summary
I re-checked the 27 F-D2 findings (design chain, COMLab then GASLab) against today's tree on `audit-T-AUD-fixes-20261211` (HEAD `704bb694`). Each finding has one row in `audit/recheck_20261213/findings_D2.csv` and one probe in `audit/recheck_20261213/probes_D2/`.

Verdict counts: **FIXED 7, OBSOLETE 1, PARTLY 9, STILL_PRESENT 10** (`check_slice.py D2` → `OK slice D2: 27 findings; FIXED 7, OBSOLETE 1, PARTLY 9, STILL_PRESENT 10`).

- FIXED: F-D2-1 (`e8f1e840`), F-D2-2 (`c2292c9f`), F-D2-6 (`03fd02c7`, docs follow code), F-D2-10 and F-D2-11 (`0e0f2095`), F-D2-23 (`b8154a35`), F-D2-24 (`b8154a35`, `634cefcd`).
- OBSOLETE: F-D2-5.
- PARTLY: F-D2-3, -7, -8, -9, -12, -15, -19, -20, -27.
- STILL_PRESENT: F-D2-4, -13, -14, -16, -17, -18, -21, -22, -25, -26.

## Still present (HIGH)
- **F-D2-4** (HIGH, STILL_PRESENT): on the production path every verdict still shows component group `engine`, no subsystems, the placeholder step "See diagnostic verdict for next steps." and 0.0 % power loss. Evidence: `$PY -I -B audit/recheck_20261213/probes_D2/F-D2-4.py`. The report probe `test_d2_default_path_runs_stage_c_and_d` fails with `enrichment: engine [] ['See diagnostic verdict for next steps.']` and `power_loss: 0.0`. The placeholders are hard-coded at `labs/comlab/registry/integration_shim.py:1512,1525,1532-1533`. `PowerLossAnalytics` is injected (`fault_atlas_router.py:160`) and never called (`router calls a self._analytics method: False`). ADR-0012 retired the KG half by design. The power-loss half and the placeholder enrichment remain.
- **F-D2-3** (HIGH, PARTLY, not fully fixed): ADR-0012 now makes REG-V2 the only path and supersedes ADR-0006. But ADR-0010 is still `Accepted` with `MIN_CONFIDENCE_THRESHOLD = 0.70` (ADR-0010:3, :16), a floor the v2 path does not apply (`integration_shim.py:1503`). PRD:503 still sends rule edits to `comlab/config/`.
- F-D2-1 and F-D2-2 (HIGH) are FIXED.

## OBSOLETE and what replaced it
- **F-D2-5**: replaced by **nothing**. The KG (`comlab/config/kg/`), `global_fault_registry.json` and `tests/e2e/test_kg_registry_consistency.py` are deleted (ADR-0012; `494254d8`, `148d769d`). HLD §5.5 is marked RETIRED (HLD:487). The shim fills `fault_enrichment` with nothing to pair against. Residue: HLD:800 still names the deleted test as the build-break gate.

## Files changed
- `repo/audit/recheck_20261213/findings_D2.csv` (new, 27 rows + header)
- `repo/audit/recheck_20261213/probes_D2/F-D2-1.py` … `F-D2-27.py` (new, 27 files)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-666.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-666.md` (new, this file)

## Commands executed
- First action: `git status --porcelain`, `git branch --show-current`, `check_slice.py D2 | head -3` (→ `ERROR findings_D2.csv missing`), `grep -cE "^\| (F-D2-[0-9]+) \|" audit/FINDINGS.md` (→ `27`); preconditions (→ `checked`).
- The report probes and scripts: `audit/scratch/D2/test_d2_probes.py`, `test_d2_gaslab_probes.py` (run with a stub for the deleted `comlab.projection`), `d2_model_fields.py`, `d2_enum_diff.py comlab|gaslab`, `d2_bdd_trace.py comlab|gaslab`, `d2_prd_trace.py comlab|gaslab` (with `PYTHONIOENCODING=utf-8`).
- `git log -S` / `--grep` for the fix commits (e.g. `git log --oneline -S 'has no \`dna_gate\`' -- labs/gaslab/docs/HLD_GASLab.md` → `634cefcd`).
- `$PY -I -B audit/recheck_20261213/probes_D2/F-D2-<n>.py` for n = 1..27.
- `py -m ruff check`, `py -m ruff check --select S`, `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe` on `probes_D2/`.
- Verification steps 1 and 2.

## Validation evidence
- Step 1: `timeout -k 5 60 $PY -I -B audit/recheck_20261213/check_slice.py D2 | tail -3` → `OK slice D2: 27 findings; FIXED 7, OBSOLETE 1, PARTLY 9, STILL_PRESENT 10` (exit 0). The previous decisive failure `ERROR findings_D2.csv missing` is gone.
- Step 2: `git status --porcelain` →
  ```
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-666.md
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-667.md
  ?? apps/wired/audit_tasks/progress_notes/T-AUD-668.md
  ?? audit/recheck_20261213/findings_D2.csv
  ?? audit/recheck_20261213/probes_D2/
  ?? audit/recheck_20261213/probes_D3_R0/
  ?? audit/recheck_20261213/probes_P1-P5/
  ```
  The RESULT file adds `apps/wired/audit_tasks/results/RESULT_T-AUD-666.md`. Parallel-slice files, left alone: `progress_notes/T-AUD-667.md`, `T-AUD-668.md`, `probes_D3_R0/`, `probes_P1-P5/`. At the start, `progress_notes/T-AUD-664.md`, `-665.md`, `-680.md`, `findings_C5_C6.csv`, `probes_C5_C6/`, `probes_D1/` and `audit/accuracy_20261213/` were also untracked. Cowork committed them during the run (`f429b676`, `704bb694`). I did not touch them.
- Probes: 27/27 run with exit 0 and print a `RESULT:` line that agrees with the csv verdict.
- Gates on the probes: ruff `All checks passed!`; ruff S `All checks passed!`; pyright `0 errors, 0 warnings, 0 informations`.

## Criteria
| # | criterion | status | evidence |
|---|---|---|---|
| 1 | Step 1 prints `OK slice D2: 27 findings;` and the verdict counts | MET | `OK slice D2: 27 findings; FIXED 7, OBSOLETE 1, PARTLY 9, STILL_PRESENT 10` |
| 2 | RESULT gives the verdict counts, the `## Still present (HIGH)` list, and each `OBSOLETE` with its replacement or `nothing` | MET | `## Summary`, `## Still present (HIGH)`, `## OBSOLETE and what replaced it` above |

## Decisions the task did not specify
- **Report probes that no longer import.** `test_d2_probes.py` imports the deleted `comlab.projection`. I loaded it with a stub instead of editing it, because the report file is evidence. F-D2-10/11 test the composition builders that replaced the projector (`_build_dtc_dna_view`, `_build_obd_dna_view`).
- **Design moved since 2026-10.** If the docs now record the shipped behaviour, the finding is FIXED (F-D2-6, F-D2-24). If the target is deleted and nothing replaces it, the finding is OBSOLETE (F-D2-5). If any part still reproduces, the finding is PARTLY or STILL_PRESENT. F-D2-4 is STILL_PRESENT, not PARTLY: the user-visible output reproduces exactly, although the KG half is a ruled retirement.
- **F-D2-12 reachability.** I checked both inbound shapes. The codes are reachable through `vehicle_dna` (since `c2292c9f`) but not through `metadata`, which is what the composition sends (`composition.py:235`). So the verdict is PARTLY.
- **`fix_commit` on PARTLY rows** names the commit for the fixed part, tagged `(part)`. FIXED rows name the full fix.
- **How the csv was written.** I wrote the rows with the Write tool, then re-serialised them with Python `csv` (see the note, `Assumptions worked past`). The shell heredoc failed, and the guard refused a generator script.

## Pre-existing changes preserved
All untracked files of other slices and rows (listed under Validation evidence) were left untouched. No tracked file was modified.

## Rollback
Nothing is committed. To undo this row, delete the four new paths: `audit/recheck_20261213/findings_D2.csv`, `audit/recheck_20261213/probes_D2/`, `apps/wired/audit_tasks/progress_notes/T-AUD-666.md` and this RESULT. No tracked file changed.

Branch and log (no commit made, as the task says):
```
$ git -C repo branch --show-current
audit-T-AUD-fixes-20261211
$ git -C repo log --oneline -1
704bb694 T-AUD-665 ledger: accepted
```

## Remaining risks or uncertainties
- F-D2-3: I did not search the whole chain for a REG-V2 rule-schema and scoring spec (e.g. `labs/comlab/registry/docs/`). If one exists in the chain, the remaining part narrows to ADR-0010 and PRD:503.
- F-D2-26: the contradicted scenario (BDD_GASLab.md:30-34 vs `test_rule_engine.py:173`) was not re-checked; only the orphan count (9) was.
- F-D2-16: orphans rose from 11 to 19. Part of the rise is BDD scenarios that still describe the retired v1/KG path. T-AUD-669 may want to split "retire stale scenarios" from "add tests".
- The fixed-text summary lines of the F-D2-15, -19, -20 and -27 probes are not computed. The decisive evidence is the grep output above each summary line.

## Seen, not in scope
- `labs/comlab/docs/COMLab_LLD.md:102`: the delta row still says "a `metadata: SessionMetadata` block is required", but since `c2292c9f` a request may send `vehicle_dna` instead.
- `labs/comlab/docs/COMLab_PRD.md:64` and `COMLab_HLD.md:80`: the delta rows say the code passes VALID+BORDERLINE, but `lab_pipeline_aggregator.py:347` also passes EXTERNAL_O2_SUSPECT (overlaps F-D2-13).
- `audit/scratch/D2/test_d2_probes.py` and `d2_figures.py` no longer import (deleted `comlab.projection`, `comlab.schemas.lab_dna_views`). `d2_prd_trace.py` crashes on cp1252 stdout without `PYTHONIOENCODING=utf-8`. This is audit tooling drift.
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml:10` scope 1990-2020 is the ontology's own data value (also F-D2-27).

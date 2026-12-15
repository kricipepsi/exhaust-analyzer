# T-AUD-777 progress note

Logic audit, area COMLab registry tools (`labs/comlab/registry/tools/`). Plan: NONE.

## Readiness

- (a) Starting state matches the task. `git status --porcelain` printed nothing; branch
  `audit-T-AUD-fixes-20261211`; BASE `0c8c6092`; `check_area.py T-AUD-777 --list | wc -l` printed `3`. Preconditions
  printed `checked` with no `MISSING` line.
- (b) The gate fails for the intended reason: no area file exists yet, so step 1 can only print
  `ERROR no area file ...` until the deliverable is written.
- (c) Decisive expected value, derived independently: `--list` gives 3 in-scope files, so step 1 must print
  `OK area T-AUD-777: 3 modules read, ...`. The checker counts `D<n>` rows and runs each probe. P2 gives classes 1-7.
- (d) No contradiction or missing decision prevents the work. One soft drift is recorded below.
- (e) Teach-back: I write one area file that records a full read of the 3 tools files, rules lead L1, and lists each
  logic defect with a probe under `probes/T-AUD-777/`. The decisive check is `check_area.py T-AUD-777`, which must print
  the OK line and exit 0, with every probe printing `REPRO D<n>`.

## Assumptions worked past

- P1 says 1370 lines, but `wc -l` now gives 1371. `git log b2f3636c..HEAD -- labs/comlab/registry/tools/` shows
  `39eeb9b0 agy: T-AUD-735`, which added an `output_path` parameter to `render_case_library.main` (+1 line). The file
  count (3) still matches, so this is a SOFT drift and needs no blocker JSON. I audited the tip as it is.
- The live corpus reader `apps/wired/v7/load_corpus.py` reads `apps/wired/v7/data/cases_petrol_v7.csv`, not
  `corpus_curated.csv`. The in-repo consumers of the tools' outputs are the registry tests (`test_*_rules.py`,
  `test_build_corpus.py`, `test_render_case_library.py`) and `v3/gen_c*_synth_seed.py`. So I used the corpus CSV and
  `corpus_meta.json` as the consumer contract for L1.
- A probe must write no file. For the render probes I replace the module-level `open` name. Reads pass through and the
  HTML write goes to memory.

## Work log

- I read the charter `## Data-flow map` (no stage reads the offline tools), `## Boundary invariants` (none for this
  area), `## Defect classes` (7, P2) and the T-AUD-672 reading-list row, then the 3 in-scope files in full and
  `apps/wired/v7/load_corpus.py` as reference.
- I checked the consumer contract on the tracked outputs: `corpus_curated.csv` (252 rows, 68 columns, every column the
  renderer reads is present), and `corpus_meta.json` (281 master rows: 241 keep, 40 drop, 11 new, relabel 0).
- 8 defects, all reproduced: D1-D2 (class 5, `dtcs` separator), D3-D4 (class 3), D5-D8 (class 4). L1 is CONFIRMED.
  Class 2 found no defect.
- Probe artefact fixed during the work: loading `build_corpus.py` through `spec_from_file_location` without a
  `sys.modules` entry made pydantic raise `PydanticUserError` (`CaseMeta` not fully defined). This came from the probe
  and not the tool, so I register the module before `exec_module`.

## VERIFICATION GATE

```
# 1.
OK area T-AUD-777: 3 modules read, 8 defects (8 reproduced, 0 unreproduced)
exit=0
# 2.
ERROR missing module labs/comlab/registry/tools/__init__.py
exit=1
# 3. git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-776.md      (parallel row, not touched)
?? apps/wired/audit_tasks/progress_notes/T-AUD-777.md
?? audit/logic_20261213/areas/T-AUD-776.md                (parallel row, not touched)
?? audit/logic_20261213/areas/T-AUD-777.md
?? audit/logic_20261213/probes/T-AUD-776/                 (parallel row, not touched)
?? audit/logic_20261213/probes/T-AUD-777/
```

The previous decisive failure (`ERROR no area file`) is gone. Step 1 ran all 8 probes, and each printed `REPRO D<n>`
and exited 0.

## CODE REVIEW

- `py -m ruff check audit/logic_20261213/probes/T-AUD-777/`: All checks passed.
- `py -m ruff check --select S ...`: All checks passed (after I replaced 5 `assert` guards, S101, with `SystemExit`).
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe audit/logic_20261213/probes/T-AUD-777/*.py`:
  0 errors, 0 warnings, 0 informations (after the D4 `setattr` change).
- Probes are stdlib only and import only the app's own tool modules by path. They open no network and write no file:
  the D2/D8 render replaces the module's `open` for write modes, and `git status` shows no new file outside the scope.
  Each prints `NOREPRO D<n>` and exits 1 when the code behaves as expected.
- Scope: no engine, lab, UI, corpus, charter, checker or ledger edit. `git diff --stat` is empty, so no tracked file
  changed.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + read + readiness | 2026-12-14T11:20:15Z | 2026-12-14T11:22:59Z | 2.7 | ABSENT (no context meter in this session) |
| probes + area file + verification | 2026-12-14T11:22:59Z | 2026-12-14T11:26:18Z | 3.3 | ABSENT |
| note + RESULT (finish line) | 2026-12-14T11:26:18Z | 2026-12-14T11:27:20Z | 1.0 | ABSENT |
| total | 2026-12-14T11:20:15Z | 2026-12-14T11:27:20Z | 7.1 | ABSENT |

Minutes come from `date -u +%FT%TZ` readings and a Python difference. The stop rule (60 min) was not reached.

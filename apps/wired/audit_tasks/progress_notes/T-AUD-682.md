# Progress Note — T-AUD-682

## Readiness Challenge

- **(a) Starting state matches task:** Clean `git status --porcelain` (empty), branch `agy/T-AUD-682` (expected worktree branch per lane override), BASE `508e0b41`; all 6 precondition files present (`checked`, 0 missing); `audit/logic_20261213/probes/T-AUD-682/source_strength.py` and `audit/SOURCE_STRENGTH_20261219.csv` do not yet exist.
- **(b) Test fails for intended reason:** Verification Step 1 expects base: `audit/logic_20261213/probes/T-AUD-682/source_strength.py` does not exist; Step 2 expects `audit/SOURCE_STRENGTH_20261219.csv` does not yet exist.
- **(c) Independently derived decisive expected value compared with test:** Direct inspection of `FACTS.csv` (2232 facts: 830 `DESIGN_PARAMETER`, 809 `PARTLY`, 593 `CONFIRMED`), `FACT_MEMBERS.csv`, and `apps/wired/audit_tasks/codeaudit/claims_*.csv` yields 259 matching member-claim rows across 237 distinct `PARTLY`/`DESIGN_PARAMETER` facts (238 in `labs/comlab/registry/rules/*.json`, 21 in `labs/comlab/registry/integration_shim.py`, 0 in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml`), and `cases_petrol_v7.csv` contains 314 v7 cases; therefore `audit/SOURCE_STRENGTH_20261219.csv` will have header `fact_id,status,class,file,line,owner,case_count,value,unit` and 260 lines (1 header + 259 data rows, > 1).
- **(d) No contradiction or missing decision prevents implementation:** No hard blocker; all 4 target paths are authorised in `### Files to touch ###`, all 238 rule JSON lines resolve to a `rule_id`, and the 5 module-level shim constants have a clear owner convention recorded below.
- **(e) Teach-back:** Deliver `audit/logic_20261213/probes/T-AUD-682/source_strength.py` which joins `PARTLY`/`DESIGN_PARAMETER` facts against COMLab rule JSON, GASLab ontology, and shim code claims, runs every v7 corpus case once via `diagnose()` to count winning rules and GASLab `chemical_state` occurrences, and writes the ranked `audit/SOURCE_STRENGTH_20261219.csv`, plus the progress note and `RESULT_T-AUD-682.md` with the top 30 grouped by topic. The decisive check is running `source_strength.py` from `apps/wired` to print kept-fact and case counts, confirming the CSV header and row count (> 1) with every row naming an owner and count/`n/a`, and confirming a clean write scope in `git status --porcelain`.

## Assumptions worked past

1. **Row granularity (one row per matching claim site):** R4's CSV columns include `file,line,owner,value,unit`, which belong to each code claim site; emitting one row per matching `(fact_id, member claim)` preserves all 259 sites across the 237 distinct facts without dropping secondary sites.
2. **Module-level constants in `integration_shim.py`:** 5 matched lines (L133, L134, L138, L139, L143) are top-level constants outside any `def`; we record their owner as `<module>:<NAME>` (e.g. `<module>:_TIER_BONUS_DEFINITIVE`) and `case_count = n/a`.
3. **Capturing GASLab `chemical_state` in a single `diagnose()` pass:** `OrchestratorOutboundResponse` does not expose `chemical_state`, so `source_strength.py` wraps `wired.composition._run_gaslab` in memory while calling `diagnose()` once per v7 case to capture `gas_output.chemical_state` without altering production code.
4. **Zero ontology rows in `claims_gaslab.csv`:** Currently `claims_gaslab.csv` contains 0 claims pointing at `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (all rows are `.py` files); the script still implements the YAML state-owner resolver and `chemical_state` counting so it satisfies R1–R3 generally.
5. **Deterministic tie-breaking:** R4 specifies sorting by `case_count` descending with `n/a` last; ties in `case_count` are broken by `(fact_id, file, int(line))`.
6. **Worktree-safe `sys.path` bootstrap:** `source_strength.py` resolves `REPO_ROOT = Path(__file__).resolve().parents[4]` and prepends `apps/wired` and the 7 `labs/<lab>` paths to `sys.path` so imports resolve inside the active worktree/clone regardless of editable venv paths.

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Static checks on `audit/logic_20261213/probes/T-AUD-682/source_strength.py`:**
  - `C:/4DApp/.venv/Scripts/python.exe -m py_compile audit/logic_20261213/probes/T-AUD-682/source_strength.py` → exit 0
  - `py -m ruff check audit/logic_20261213/probes/T-AUD-682/source_strength.py` → exit 0 (`All checks passed!`)
  - `py -m ruff check --select S audit/logic_20261213/probes/T-AUD-682/source_strength.py` → exit 0 (`All checks passed!`)
  - `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe audit/logic_20261213/probes/T-AUD-682/source_strength.py` → exit 0 (`0 errors, 0 warnings, 0 informations`)
- **Verification Step 1 (script run from `apps/wired`):**
  - Base: script did not exist.
  - After: exit 0 (37s); printed:
    - `T-AUD-682 source_strength summary: wrote audit/SOURCE_STRENGTH_20261219.csv`
    - `kept_facts=237 matched_rows=259`
    - `v7_cases_run=311 v7_cases_skipped=3 total_v7=314`
- **Verification Step 2 (CSV header & line count):**
  - Header: `fact_id,status,class,file,line,owner,case_count,value,unit`
  - Line count: `260` (1 header + 259 data rows; > 1)
  - Row validation: `bad_owner=0`, `bad_count=0`, `sort_order=OK` (79 nonzero counts descending, 159 zeros, 21 `n/a` last).
- **Verification Step 3 (`git status --porcelain`):**
  - Only the 4 files in `### Files to touch ###` appear as untracked/new (no commits run per agy worktree lane rule; Cowork promotes and commits).

## CODE REVIEW

- **Scope (BLOCKING):** PASS — only the 4 authorised paths in `### Files to touch ###` were created; no register, rule, ontology, wiki, or ledger file was modified.
- **Contracts (BLOCKING):** PASS — `audit/SOURCE_STRENGTH_20261219.csv` has exact columns `fact_id,status,class,file,line,owner,case_count,value,unit` sorted descending by `case_count` with `n/a` last; `source_strength.py` writes only the CSV.
- **Provenance (BLOCKING):** PASS — no domain numeric literals introduced; all counts come directly from running the v7 corpus once through `wired.diagnose()`.
- **Boundaries (BLOCKING):** PASS — probe lives under `audit/logic_20261213/probes/T-AUD-682/`; no cross-lab imports inside `labs/`.
- **Tests:** PASS — no network access; exercised over the full 314-case v7 corpus (`311 ran, 3 skipped`).
- **Structural craft:** Clean, typed Python 3.14-compatible script; `wired_composition._run_gaslab` monkeypatch is strictly scoped in `try/finally` inside `_run_v7_corpus`.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-18T23:34:16Z | 2026-12-18T23:39:17Z | 5.0 | ABSENT |

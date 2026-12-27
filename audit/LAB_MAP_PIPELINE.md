# Lab map pipeline (per-lab "prime factor" maps)

Operator 2026-12-27: after the floorplan of the whole app (`floorplan/`), map each lab in depth, one folder per lab.
Source proposal: `UNEV_prop.md` (operator download, COMLab only). This file is the version adapted to 4DApp.

**Output:** `labs/<lab>/map/MAP.md` (for people) and `labs/<lab>/map/map.json` (all data, for tools), for every lab:
comlab, dnalab, dtclab, gaslab, obdlab, semantic, symptomlab, vinlab.
**Generator:** `audit/tools/lab_map.py`, stdlib only, deterministic (two runs give the same bytes).

```bash
python audit/tools/lab_map.py              # every lab (run from the repo root)
python audit/tools/lab_map.py gaslab       # one lab
python audit/tools/lab_map.py --check      # exit 1 when a written map is stale
```

## 1. What changed from the proposal, and why

| proposal | here | what it improves | what it costs |
|---|---|---|---|
| pyright JSON, grimp, pyan3/code2flow, vulture, coverage.py | one `ast` pass in `lab_map.py` | nothing to install (the venv stays as frozen); one tool, one output; the same run on every lab | name-based, not type-resolved: a field or method name shared by two classes merges their counts |
| COMLab only | all 8 labs, the same sections | maps compare across labs; the stress and simplify skills get the same input | lab-specific facts (rule shape, DEP rows) are read only where the file exists |
| grimp / import-linter as a CI gate | the rule of `audit/tools/isolation.py` (imported, not copied), code and tests | one source for the sanctioned exceptions (dnalab -> vinlab, symptomlab) | no CI gate: `isolation.py` stays the gate |
| Understand Anything (LLM graph) | not used | deterministic and free; `floorplan/` already gives the browsable view | no LLM summaries of business flows |
| doc-vs-code audit with an LLM skill | deterministic name check (section 12) | every hit is a line and a name, cheap to re-check | finds only names that are gone, not prose that is wrong |
| mutmut on rule operators | not run | the map stays a read-only survey | operator boundaries (`<` vs `<=`) stay for the stress skills |
| coverage.py branch sieve | step 9, not run by default (ABSENT in each map) | no install; the map never reports a coverage it did not measure | unexecuted branches are not in the map |

## 2. The four axes, applied to every lab

The proposal's four "prime factor" axes stay. The map fills them by rule, the same way for every lab:

- **A. Boundary schema atoms** (MAP section 5): each class with annotated fields (Pydantic models, dataclasses,
  TypedDicts, mirrors). Per field: reads (attribute loads + `obj["key"]` + `.get("key")` in non-test code repo-wide),
  writes (keyword args + attribute stores), data refs (the name as a token in the lab's JSON/YAML/CSV). `orphan` = no
  read and no data ref. COMLab adds the DEP-n rows of `docs/CROSS_LAB_DEPENDENCIES.md` with live reads per field.
- **B. Decision tables and gates** (section 6): module-level literal tables with 3 or more entries, and runtime
  functions with 6 or more branch nodes. These are the candidates for truth tables and BDD rows.
- **C. Pure kernels and the I/O shell** (section 7): a function is pure when its body has no I/O call (file, print,
  env, logging, clock, random, yaml/json load, tracer span, `global`) and no resolved in-lab callee is impure
  (fixed point). Pure kernels are the candidates for property tests; the impure list is the shell.
- **D. Data and rule atoms** (section 8): every JSON/YAML/CSV file of the lab (and the semantic vocabularies), its size,
  its entry count and the Python files that name it. A JSON file with a `rules` list is split into rule atoms: id,
  competition group, base weight, evidence count by kind and tier, precondition.

## 3. Steps (what `lab_map.py` does, in order)

1. **Inventory** (section 2): runtime modules (the package, COMLab `registry/`) and offline modules (`tools/`, scripts
   at the lab root). LOC, defs, T-AUD markers per module; a mermaid graph of the runtime in-lab imports.
2. **Public surface** (section 3): every name that a file outside the lab imports from it, with the importers.
   `missing in lab` = a stale importer (often an old probe under `audit/`).
3. **Isolation** (section 4): outbound top-level imports; forbidden cross-lab imports by the `isolation.py` rule.
4. **Axis A** (section 5), **5. Axis B** (section 6), **6. Axis C** (section 7), **7. Axis D** (section 8).
8. **Call graph** (section 9): in-lab caller -> callee by name (local defs, `from` imports, `self.`/`cls.`, module
   aliases). A call through an unresolved object is not followed.
9. **Dead-code sieve** (section 10): a def whose name occurs nowhere else in non-test Python (names, attributes,
   identifier strings, kwargs) and in no lab data file; decorated and dunder defs are skipped. Test-only defs are
   listed apart. Branch coverage is the optional extension: `pip install coverage` in a throwaway venv under
   `C:/4DApp/recheck/`, then `pytest --cov=<pkg> --cov-branch labs/<lab>/tests`. The map says ABSENT until then.
10. **Edge-case markers** (section 11): T-AUD ids inside each def's lines, most first.
11. **Doc drift** (section 12): backticked code-like names in `README.md` and `docs/**/*.md` (no ARCHIVE) that
    occur nowhere in code, data, def names or argument names.

Skipped paths: `.git`, venvs, `egg-info`, `research`, `graph`, `temp`, `docs`, `wiki`, `tasks`, `audit_tasks`, `audits`,
`ARCHIVE`, `Vault` (Obsidian code copies), `floorplan`, and `map` (the tool's own output; reading it back made every
name look referenced in the first trial run).

## 4. How to use a map

- **A map line is a lead, not a finding.** A dead candidate, an orphan field or a drift name enters a row only after
  a probe or a grep at the cited place confirms it (rule: claims need a document). Name-based counts can hide a dead
  field behind a live field of the same name in another class, so `orphan` is the reliable direction and a non-zero
  read count is not proof of a live reader.
- `simplifying-lab-by-root-cause`: sections 11 (markers per def), 6 (decision-heavy defs) and 10 (dead candidates).
- `stressing-<lab>-logic`: sections 3 (entry points), 5 (fields to mutate) and 8 (rule atoms).
- Authoring a row: cite the map section and the commit in the header line of the map.
- After a row changes a lab, regenerate its map in the same commit; `--check` shows a stale map.

## 5. Limits (measured, not assumed)

- Name-based resolution: no type inference. Calls through instance variables other than `self`/`cls` are not followed.
- The I/O list is a fixed name list (`IO_NAMES`, `IO_ATTRS`). A method named like an I/O call (`.load`, `.info`) marks
  its caller impure. The reason is printed, so each one can be checked.
- Dynamic dispatch by built strings (`getattr(x, "detect_" + name)`) is not seen; the dead sieve can list such a def.
- Coverage, type-resolved readers and mutation testing are ABSENT (section 13 of every map).

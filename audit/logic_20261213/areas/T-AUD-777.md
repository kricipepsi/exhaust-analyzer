# Logic Audit — T-AUD-777 (COMLab registry tools: corpus build and case-library render)

- **Row:** `T-AUD-777`
- **Tip SHA:** `0c8c6092` (`git rev-parse --short=8 HEAD`; task pinned `b2f3636c`; `39eeb9b0` (T-AUD-735) added the
  `output_path` parameter to `render_case_library.main` between them, +1 line)
- **Scope command:** `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-777 --list`

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `labs/comlab/registry/tools/__init__.py` | 4 | Package marker (`__all__ = []`). | none |
| `labs/comlab/registry/tools/build_corpus.py` | 548 | One-shot curation of the master CSV into `corpus_curated.csv` + `corpus_meta.json`: the cvsgaps drop/keep map, the per-case disposition waterfall (keep sentinels, keep baselines, cvsgaps drop, pipeline-bug keep, scope drop, default keep), the `dtcs` cell parse, the NEW- placeholder rows for three new families, and the CSV/meta contract check. | none (offline tool); writes the corpus CSV columns and `CaseMeta` |
| `labs/comlab/registry/tools/render_case_library.py` | 819 | Renders `corpus_curated.csv` into `docs/case_library.html`: groups by `expected_top_fault_family` (empty family as "(no family)"), sorts families and case ids, labels units (HC/NOx ppm, CO/CO₂/O₂ %, MAP kPa, MAF g/s, ECT °C), parses the `dtcs` cell into badges, and emits the client-side search and view toggle script. | none (offline tool); reads the corpus CSV columns |

Reference only (R1): `apps/wired/v7/load_corpus.py` reads `apps/wired/v7/data/cases_petrol_v7.csv`, not
`corpus_curated.csv`. The in-repo readers of the tools' outputs are the registry tests (`test_build_corpus.py`,
`test_render_case_library.py`, `test_{vacuum_leak,overheating,charging_system,mechanical_wear,non_starter}_rules.py`) and
`v3/gen_c{2,3,4}_synth_seed.py`.

## Leads

- **L1:** `CONFIRMED (D1, D2, D3, D4)` — class 5: the corpus `dtcs` column separates codes with `|` (`case_018`,
  `case_047`, `case_048`, `case_050`) and once with `; ` (`NEW-charging_system-03`). Both tools split on `,` only
  (`labs/comlab/registry/tools/build_corpus.py:267`, `labs/comlab/registry/tools/render_case_library.py:630`). The
  tracked `corpus_meta.json` already records `dtcs: ["P0171|P0300"]` for `case_018` (D1, D2). Class 3: an empty family
  skips the scope check and is kept with a made-up rationale (`labs/comlab/registry/tools/build_corpus.py:318`, D3). The
  NEW- placeholder rows have blank measurements but expect `named_fault` at 0.65-0.90
  (`labs/comlab/registry/tools/build_corpus.py:360`, D4). Class 2: no defect. The renderer's unit labels match the
  column ranges in `corpus_curated.csv` (HC 0-26710 → ppm, CO 0-8 → %, NOx 0-1500 → ppm, ECT 5-120 → °C, MAP 30-100 →
  kPa; `labs/comlab/registry/tools/render_case_library.py:648`), and `build_corpus.py` converts no unit.

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 5 | `labs/comlab/registry/tools/build_corpus.py:267` | MEDIUM | `audit/logic_20261213/probes/T-AUD-777/D1.py` | `classify_case` splits `dtcs` on `,` only. The corpus cell for `case_018` (codes `P0171` and `P0300` joined by a pipe) becomes one `CaseMeta.dtcs` item that holds the pipe, and the tracked `corpus_meta.json` holds 4 such entries. Expected: `['P0171','P0300']`, each a code that matches `DTC_REGEX` (`labs/dtclab/dtclab/schemas/vocabulary.py:109`). |
| D2 | 5 | `labs/comlab/registry/tools/render_case_library.py:630` | MEDIUM | `audit/logic_20261213/probes/T-AUD-777/D2.py` | The renderer's fallback split is on `,` only. `case_018` renders one badge that holds both codes and the pipe, and `NEW-charging_system-03` renders `P0562; P0300`. Expected: one badge per DTC (`DTC_REGEX`, `vocabulary.py:109`). |
| D3 | 3 | `labs/comlab/registry/tools/build_corpus.py:318` | MEDIUM | `audit/logic_20261213/probes/T-AUD-777/D3.py` | The `family and` guard skips the petrol-v1 scope check when `expected_top_fault_family` is blank. The case falls to the default rule and is kept with rationale "Core diagnostic case for family ''". Expected: a blank family is not in `PETROL_V1_FAMILIES` (`:238`), so it is not kept as a core case (the code's own "Verify family is in petrol v1 scope" rule). |
| D4 | 3 | `labs/comlab/registry/tools/build_corpus.py:360` | MEDIUM | `audit/logic_20261213/probes/T-AUD-777/D4.py` | `build_new_case` writes 11 NEW- rows into the curated CSV. Each has every gas, OBD and DTC column blank, yet `expected_state="named_fault"` and confidence `0.65`-`0.90` (lines 360-362). Expected: a blank input gets no named-fault expectation. The code's own comment (`:363-365`) calls these rows slot placeholders, and charter class 3 says missing input is not a value. The bounds `0.65`/`0.90` have no citation; a domain value needs a source. |
| D5 | 4 | `labs/comlab/registry/tools/build_corpus.py:51` | LOW | `audit/logic_20261213/probes/T-AUD-777/D5.py` | No `CaseMeta(...)` call produces `disposition="relabel"` or sets `relabel_to`. The `relabel` literal, `relabel_count` (always 0 in `corpus_meta.json`), and the `"relabel"` arms in `main()` (`:483`, `:534`) are dead. Expected: each disposition has a producer, or the literal does not list it (the module docstring describes the outputs). |
| D6 | 4 | `labs/comlab/registry/tools/build_corpus.py:33` | LOW | `audit/logic_20261213/probes/T-AUD-777/D6.py` | `MASTER_CSV` (`apps/wired/harness/data/cases_petrol_master_v6.csv`) and `BLUEPRINT` (`apps/wired/_jaeger/runs/20260527-044325/FAILURE_BLUEPRINT.md`) are not in the repo, so `main()` raises `FileNotFoundError`. Expected: the docstring (`:7`) says a re-run is idempotent on the same inputs, so the inputs must be present for a re-run. The tracked corpus also diverges from the script's output (hand-filled NEW- rows), so it cannot be regenerated. |
| D7 | 4 | `labs/comlab/registry/tools/render_case_library.py:44` | LOW | `audit/logic_20261213/probes/T-AUD-777/D7.py` | `meta_family_counts` is built from `corpus_meta.json` (lines 40-48) and never read. The docstring (`:4`) says the tool consumes `corpus_meta.json`, but the meta has no effect on the HTML, and nothing cross-checks CSV against meta family counts. Expected: a computed value is read (defined-but-unread is a defect, writing-4dapp-python-code anti-orphan rule). |
| D8 | 4 | `labs/comlab/registry/tools/render_case_library.py:715` | MEDIUM | `audit/logic_20261213/probes/T-AUD-777/D8.py` | The emitted search handler computes `searchInput.value.toLowerCase().strip()`. JavaScript strings have no `strip()` (the method is `trim()`), so every input event throws `TypeError` before the filter. The card filter, section hiding and sidebar count update (lines 718-758) never run. Expected: the search box filters cards (placeholder text, line 573). |

## Out-of-scope leads

- `labs/comlab/registry/corpus_curated.csv:209`: `case_011` has a blank `expected_top_fault_family` while
  `expected_top_fault=invalid_input`, so the case library files it under "(no family)" and `corpus_meta.json` records
  family `''`; the corpus data, not the tools, owns the label (T-AUD-672, registry slice).

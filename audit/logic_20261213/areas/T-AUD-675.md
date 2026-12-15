# T-AUD-675 — logic audit, area DTCLab

- Row: `T-AUD-675`
- Tip: `5b2f3e45` at the First action; `dbee4258` at writing (the two later commits are T-AUD-674 and a register
  resync; `git diff --stat 5b2f3e45 HEAD -- labs/dtclab` is empty).
- Scope: `C:/4DApp/.venv/Scripts/python.exe -X utf8 audit/logic_20261213/check_area.py T-AUD-675 --list` (10 files,
  1221 lines). Reference only: `labs/dtclab/dtclab/schemas/` (T-AUD-779), `labs/dtclab/dtclab/config/`,
  `apps/wired/wired/composition.py::{_build_dtc_dna_view,_run_dtclab}`, `apps/ui/ui_payload.py::split_dtc_tokens`.

## Modules read

| module | lines | what it decides | boundaries |
|---|---|---|---|
| `labs/dtclab/dtclab/__init__.py` | 7 | Exports `DataFusionSanitizer` as the package surface. | B6 (entry) |
| `labs/dtclab/dtclab/core/__init__.py` | 1 | Docstring only. | none |
| `labs/dtclab/dtclab/core/data_fusion_sanitizer.py` | 151 | Pipeline order: validate DTC lists, extract freeze frame, classify historical context, evaluate Mode $06, map confirmed DTCs to routing tags, add coolant cross-field tags, validate `DTCLabPayload`. | B2 (consumes `DtcLabDnaView \| None`), B6 (emits the payload) |
| `labs/dtclab/dtclab/core/dtc_ingestion_gate.py` | 53 | Raises `DTCFormatError` on the first code not full-matching `DTC_REGEX`; returns the list unchanged (duplicates kept). | B6 |
| `labs/dtclab/dtclab/core/freeze_frame_extractor.py` | 205 | Raises on a missing mandatory PID; builds `FreezeFrameRecord`; derives the 7 `ff_*` flags; coolant / fluid cross-field tag. | B3 (mirrors the 12 mandatory PIDs), B6 |
| `labs/dtclab/dtclab/core/historical_context_classifier.py` | 36 | `HistoricalFaultContext` from ECT / RPM / load, strict comparisons, cold-start first. | B6 |
| `labs/dtclab/dtclab/core/mode06_evaluator.py` | 148 | Margin tri-state (`<= 0` CRITICAL_FAIL, `<= 15` MARGINAL, else PASSED); dictionary component lookup; Euro 4+ no-start MONITOR_ABORTED override. | B6 |
| `labs/dtclab/dtclab/core/routing_tag_mapper.py` | 145 | Loads `routing_tag_map.yaml`; maps DTCs to deduplicated tags in enum order; DNA gate: None / NONE / PARTIAL emit, HIGH checks `has_catalyst` / `egr_equipped`, unknown gate fails open. | B2, B6 |
| `labs/dtclab/dtclab/family_map.py` | 102 | Routing tag to canonical family (or `None` for context-only tags). No production caller. | none (internal) |
| `labs/dtclab/dtclab/ranking.py` | 373 | `rank_candidates` / `classify_top3`: per-family max of §16 weights times §14.2 DNA factor; global Mode $06 lift. No production caller (`grep -rn "classify_top3\|rank_candidates" apps labs/comlab` is empty). | B2 (DNA factor) |

## Leads

- L1 `dna_view=None` (era3_014, `model_year=None`): REJECTED as a DTCLab defect. With `dna_view=None` the mapper
  emits every DNA-gated tag unconditionally, as its docstring and DTC_VOCABULARY §14.3 ("None ≡ NONE") state
  (`labs/dtclab/dtclab/core/routing_tag_mapper.py:105`); the sanitizer uses the view for nothing else
  (`labs/dtclab/dtclab/core/data_fusion_sanitizer.py:51`); `ranking.py:168` applies the NONE factor 0.5. The loss is
  upstream: `_build_dtc_dna_view` drops a known `has_catalyst=False` (de-cat override) when `model_year` is None, so
  a de-cat car with P0420 gets `CATALYST_HISTORY` (see `## Out-of-scope leads`, T-AUD-676). Related in-area finding:
  the view's Euro category never reaches Mode $06 (D3).
- L2 `routing_tags` / `historical_fault_context` edge cases: CONFIRMED (D1, D4). Empty input gives `[]`
  (`labs/dtclab/dtclab/core/routing_tag_mapper.py:62`). Duplicate codes: tags are deduplicated
  (`routing_tag_mapper.py:62`), the code lists keep duplicates (`labs/dtclab/dtclab/core/dtc_ingestion_gate.py:53`);
  on era3_014 `$03: [P0171, P0171]` and `[P0171]` both give NF-002 0.96, so no defect recorded. A well-formed but
  unmapped code (`P1234`) yields no tag, silently (`routing_tag_mapper.py:66`), as designed. Context thresholds are
  strict per §9 (`labs/dtclab/dtclab/core/historical_context_classifier.py:27`). Defects found: permanent ($0A) codes
  are never routed (D1), and a context is classified when no DTC is stored (D4).

## Defects

| id | class | location | severity | repro | summary |
|---|---|---|---|---|---|
| D1 | 4 | `labs/dtclab/dtclab/core/data_fusion_sanitizer.py:114` | MEDIUM | `audit/logic_20261213/probes/T-AUD-675/D1.py` | Only `confirmed_dtcs` are routed: a permanent ($0A) P0171 gives `routing_tags=[]`, a confirmed one `[LEAN_HISTORY]`. Expected: permanent codes routed as confirmed ones (wiki `01_dtc_state_lifecycle.md` "Routing implication": PERMANENT is higher-confidence than CONFIRMED; `DTC_CONFIDENCE_WEIGHTS` permanent = confirmed = 1.0; `ranking.py:257` counts permanent). On era3_014 the verdict stays NF-001 0.93 with or without the tag. |
| D2 | 1 | `labs/dtclab/dtclab/ranking.py:265` | MEDIUM | `audit/logic_20261213/probes/T-AUD-675/D2.py` | The DTC-evidence loop ignores the rule's `dna_gate`, and `_dna_factor_for_family` returns 1.0 for HIGH without the hardware check: HIGH DNA with `has_catalyst=False` and P0420 gives `routing_tags=[]` but `classify_top3=[('catalyst_failure', 1.0)]`. Expected: no catalyst candidate (docstring "families reachable from payload.routing_tags"; DTC_VOCABULARY §4.1 strict HIGH gate). Direct call only (no production caller). |
| D3 | 4 | `labs/dtclab/dtclab/core/data_fusion_sanitizer.py:107` | LOW | `audit/logic_20261213/probes/T-AUD-675/D3.py` | `sanitize` calls `evaluate_monitor` without `euro_emission_category` or `monitor_incomplete`, though it holds the DNA view, so the MONITOR_ABORTED branch (`mode06_evaluator.py:116`) is dead: `MID_A1_TID_53` at 0.0 with a EURO_6 view is CRITICAL_FAIL. Expected: the DNA era gate forwarded (evaluate_monitor docstring "DNA-derived emissions era gate"). |
| D4 | 6 | `labs/dtclab/dtclab/core/data_fusion_sanitizer.py:98` | MEDIUM | `audit/logic_20261213/probes/T-AUD-675/D4.py` | `historical_fault_context` is classified from the freeze frame with no DTC in any list: era3_014 with MIL on and no code gives `HISTORICAL_IDLE_FAULT`. Expected `UNKNOWN`, since the field is the context "at DTC storage moment" (`schemas/payload.py:62`, wiki `00_INDEX.md:171`). No COMLab consumer reads the field, so no verdict change. |
| D5 | 6 | `labs/dtclab/dtclab/core/mode06_evaluator.py:46` | MEDIUM | `audit/logic_20261213/probes/T-AUD-675/D5.py` | `classify_margin(nan)` falls through both `<=` tests and returns PASSED; `evaluate_monitor` accepts it. Expected: a NaN margin rejected or not PASSED (docstring: margin is 0-100 within limit or negative past limit). Direct call only; the UI number widget cannot send NaN. |

## Out-of-scope leads

- `apps/wired/wired/composition.py:760`: `model_year is None` makes the whole DTC DNA view `None`, which discards a
  known `has_catalyst=False` set by the de-cat override (`composition.py:206`), so DTCLab emits `CATALYST_HISTORY`
  for P0420 on a de-cat car with no model year. Owner: T-AUD-676.
- `labs/comlab/registry/integration_shim.py:630`: the shim reads only `confirmed_dtcs`; permanent codes never reach
  the registry (era3_014: `$03 P0171` gives NF-002 0.96, `$0A P0171` gives NF-001 0.93). Owner: T-AUD-672.
- `labs/dtclab/dtclab/config/routing_tag_map.yaml:28`: `^P012[0-8]$` routes P0121 to THERMAL_HISTORY, but wiki
  `05_fuel_air_metering.md:116` says P0121 ROUTES_TO LEAN_HISTORY; P2187, P2189, P0087 (LEAN) and P0219 (MISFIRE)
  from the same wiki list have no rule. Owner: none (DTCLab config is outside every row's `.py` scope); Cowork
  assigns.

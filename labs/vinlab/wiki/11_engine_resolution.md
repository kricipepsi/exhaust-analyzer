---
title: "VINLab Identity Resolution — WMI, Year, Two-Path Engine Match, OPSI Finding, Cylinder Fallback"
lab: vinlab
node_type: wiki
module: vinlab
subsystem: identity-resolution
implements:
  - "labs/vinlab/vinlab/decoder.py"
  - "labs/vinlab/vinlab/models.py"
  - "labs/vinlab/vinlab/overlay/horizon.py"
  - "labs/vinlab/vinlab/overlay/stress_rpm.py"
  - "labs/vinlab/vinlab/overlay/switches.py"
consumers:
  - "vinlab: labs/vinlab/vinlab/decoder.py RobustVINDecoder._resolve_wmi"
  - "vinlab: labs/vinlab/vinlab/decoder.py RobustVINDecoder._resolve_year"
  - "vinlab: labs/vinlab/vinlab/decoder.py RobustVINDecoder._resolve_engine"
  - "vinlab: labs/vinlab/vinlab/overlay/horizon.py euro_to_horizon"
  - "wired: apps/wired/wired/composition.py _build_obd_dna_view vin_dna.get(\"rated_rpm\") → ObdLabDnaView.rated_rpm"
  - "obdlab: ObdLabDnaView.rated_rpm RPM ceiling (rated_rpm)"
drift_guards:
  - "labs/vinlab/tests/unit/test_horizon.py"
  - "labs/vinlab/tests/unit/test_models.py"
  - "labs/vinlab/tests/unit/test_decoder.py"
tags: [vinlab, wiki, identity-resolution]
source: "labs/vinlab/wiki/11_engine_resolution.md"
role: citation-target
status: authoritative
date: 2026-06-12
companion_docset: "docs/ (HLD §5–6, DLD); VINlookup.md; decypher.md"
kg_ingestion: none
mirrors_code:
  - "vinlab/decoder.py:_resolve_wmi"
  - "vinlab/decoder.py:_resolve_year"
  - "vinlab/decoder.py:_resolve_engine"
  - "vinlab/overlay/cylinder_heuristic.py:_displacement_fallback / infer_cylinder"
owns_citations:
  - "decoder.py — _OPSI_CHECKSUM_CORRUPT_PREFIXES (T-FX-5 finding)"
  - "decoder.py — two-path engine key construction (BRAND_VDS / BRAND_POS8)"
  - "cylinder_heuristic.py — displacement-band fallback table (T-VL-7)"
related_pages: [00_index, 10_decode_scope_rules, 12_brand_cylinder_rules]
---

# 11. Identity Resolution — WMI, Year, Engine, Cylinder Fallback

> **What this page owns.** *How* VINLab turns the three identity slices of a VIN —
> manufacturer (WMI), model year, and engine — into resolved values, plus the two
> real-world data corrections that make this work on the Slovenian DMV corpus: the
> **OPSI corrupt-prefix finding** (T-FX-5) and the **cylinder-count fallback**
> (T-VL-7). The `make`/displacement *values* come from baked reference data
> (`wmi.csv`, `vds_engine_map.csv`, `vref.db`); this page owns the **resolution
> logic and the VINLab-specific numbers** (the displacement bands), not the data
> rows.

## 11.1 WMI resolution (`_resolve_wmi`) {#RULE_WMI}

The World Manufacturer Identifier normally occupies VIN positions 1–3. SAE J853's
**low-volume rule** — manufacturers building fewer than 500 units/year, signalled
by `vin[2] == '9'` — relocates the manufacturer code to positions 12–13. So the
resolver builds the extended 6-character key **first**, then falls back to the
standard 3-character key:

```
if vin[2] == '9':  try  vin[0:3] + vin[11:14]   (6-char extended key)
else / on miss:    try  vin[0:3]                (3-char standard key)
miss on both       →    VINDecodeError ("WMI not found")
```

A hit returns the `wmi.csv` row, which carries `brand`, `country`, and the
`era_hint` column (not read by the year rule, §11.2). The `country` value also
feeds the non-NHTSA checksum bypass (page 10, §10.3 path 1).

`# source: decoder.py — _resolve_wmi; SAE J853 low-volume rule (vin[2]=='9')`

## 11.2 Year resolution and the `L` collision (`_resolve_year`) {#RULE_YEAR}

Position 10 (`vin[9]`) encodes the model year via `years.csv`
(`year_code → calendar_year`, with an `era_bucket` of `ERA_1` / `ERA_3`). Three
characters are passthrough placeholders returning `None` — owned by page 10
(`#RULE_YEAR_PASSTHROUGH`).

Within the supported 1990–2010 window each year code has one year, and `L` is
1990. The decoder takes the one candidate inside the window; a code with none
(`B`–`K` are 2011–2019) returns its first candidate, which the H2 scope guard on
page 10 (§10.5) refuses.

`# source: decoder.py — _resolve_year; scope 1990–2010 (labs/comlab/wiki/04_horizon_eras.md:54)`

## 11.3 OPSI corrupt-prefix finding (T-FX-5) {#RULE_OPSI}

This is the genuinely VINLab-owned piece behind checksum bypass path 2 (page 10,
§10.3). The Slovenian DMV registration export (OPSI open-data) contains **1,866
Mexican-built Mazda VINs whose position-9 check digit is corrupt** in the source
data — they are valid vehicles with an unreliable check character. Rejecting them
on checksum would silently drop a real, in-scope population. The fix is a narrow,
named prefix allow-list that skips checksum validation for exactly those WMIs:

```
_OPSI_CHECKSUM_CORRUPT_PREFIXES = frozenset({"3MZ", "3MD", "3MV"})   # decoder.py
```

The set is deliberately closed and tied to the registry finding — it is **not** a
general "skip checksum for Mazda" rule. Widening it requires a new finding and a
follow-up task; the displacement of the boundary is a code-review concern. This
page is the durable home for *why* those three prefixes bypass the checksum, so the
rationale no longer lives only in the T-FX-5 task record.

`# source: decoder.py — _OPSI_CHECKSUM_CORRUPT_PREFIXES; T-FX-5 full-run analysis (1,866 VINs)`

## 11.4 Two-path engine resolution (`_resolve_engine`) {#RULE_ENGINE}

The engine row is matched against `vds_engine_map.csv` (indexed at load) by two
keys in priority order, both prefixed with the resolved brand so the same VDS
slice can mean different engines for different manufacturers:

```
Path A (modern):  key = f"{BRAND}_{vin[3:8]}"   → vds_full_index   (5-char VDS)
Path B (legacy):  key = f"{BRAND}_{vin[7]}"      → vds_pos8_index   (single pos-8 char)
neither matches   → None  (engine not in CSV → confidence NONE, page 04)
```

Path A is the modern 5-character VDS (`vin[3:8]`); Path B is the legacy
single-character position-8 fallback (`vin[7]`) for older vehicles whose VDS
does not carry a full engine pattern. **The shipped `vds_engine_map.csv` has no
`pos_8_only` row (0 of 12,987 rows; F-C6-10)**, so in production every lookup is Path A
and an unmatched VDS goes straight to `None`; Path B is code only, tested with
fixture rows, until a source for per-brand position-8 engine letters is found. A `None` result is **not** an exception — the
VIN is still decoded from WMI/year, but `confidence` collapses to `NONE` because
the engine — the spine of every CoC and overlay value — is unknown.

`# source: decoder.py — _resolve_engine; BRAND_VDS / BRAND_POS8 key construction`

## 11.5 Cylinder-count fallback (`infer_cylinder`, T-VL-7) {#RULE_CYLINDER_FALLBACK}

A **last-resort runtime fallback** that fires *only* when `cylinder_count == 0`
after both the CSV and `vref.db` lookups. Callers gate on `cylinder_count == 0`, so
it **never overwrites real data** — it only fills a gap. It returns a `CylinderHint`
(`count`, `config`, `induction`, `source`) where `source` records provenance:
`brand_rule`, `disp_fallback`, or `unresolved`.

Resolution is **brand-dispatched first** (the per-manufacturer engine-code tables
on page 12), then falls back to a displacement-only band table when the brand is
unknown or its rule does not fire. The displacement bands are the VINLab-owned
numbers (T-VL-7) and live here canonically:

| Displacement (L) | Inferred count | Config | Source tag |
|---|---|---|---|
| `disp <= 0` | 0 (unresolved) | — | `unresolved` |
| `0 < disp <= 0.8` | 3 | `I3` | `disp_fallback` |
| `0.8 < disp <= 2.5` | 4 | `I4` | `disp_fallback` |
| `2.5 < disp <= 3.5` | 6 | `V6` | `disp_fallback` |
| `disp > 3.5` | 8 | `V8` | `disp_fallback` |

Each band returns the majority cylinder count of the TecDoc 1Q2019 engine variants in that band (T-AUD-415,
T-AUD-429); a band covers mixed counts, so the hint is a guess, not a fact.

The config vocabulary the hint may emit is a fixed set (`I3, I4, I5, I6, V6, V8,
V10, V12, BOXER_4, BOXER_6, ROTARY, W12`); it is carried as auxiliary data, not
stored directly on `VinDNA`. The induction default is `NATURALLY_ASPIRATED` unless
a brand rule promotes it to `TURBOCHARGED` (page 12).

```
infer_cylinder(code, disp, brand):
    code empty            → _displacement_fallback(disp)
    brand in dispatch     → brand rule (page 12), else _displacement_fallback(disp)
    brand unknown         → _displacement_fallback(disp)
```

`# source: cylinder_heuristic.py — _displacement_fallback bands; _CONFIG_VOCAB; T-VL-7 task spec`

## 11.6 Why these three corrections live together

WMI resolution, the OPSI checksum finding, and the engine/cylinder fallbacks all
exist for one reason: VINLab decodes a **real, messy registry corpus**, not
textbook VINs. The standards (page 10) define the ideal; this page records the
empirically-grounded adjustments that keep legitimate Slovenian-DMV vehicles in
scope. Each adjustment is bounded and named (a closed prefix set, a gated
`count == 0` fallback) so it can never silently expand into a general override of
authoritative data.

## 11.7 Design parameters (no primary source)

No wiki section states these values. Each is a design setting; a code comment cites this section.

| name | value | file:line | source |
|---|---|---|---|
| `_WEAK_SHARE_FLOOR` | 0.50 | `vinlab/decoder.py:171` | no primary source; set by design (T-AUD-751) |
| `majority_share` ambiguity check (Path A, Path B) | 0.70 | `vinlab/decoder.py:845`, `vinlab/decoder.py:862` | no primary source; set by design (T-AUD-751); measured from the ENG-1 majority-share distribution (median ~0.71) |
| `STRESS_MIN` | 2800 | `vinlab/overlay/stress_rpm.py:11` | no primary source; set by design (T-AUD-751) |
| `STRESS_MAX` | 5000 | `vinlab/overlay/stress_rpm.py:12` | no primary source; set by design (T-AUD-751) |
| `STRESS_DEFAULT` | 3750 | `vinlab/overlay/stress_rpm.py:14` | no primary source; set by design (T-AUD-751) |
| `rated_rpm` upper bound of the 0.75 x rated band | 5000 | `vinlab/overlay/stress_rpm.py:30` | no primary source; set by design (T-AUD-751) |
| `rated_rpm` upper bound of the fixed 3750 band | 7500 | `vinlab/overlay/stress_rpm.py:32` | no primary source; set by design (T-AUD-751) |

## Graph relations (explicit)

**VINWIKI-11-IDENTITY_RESOLUTION** DESCRIBES **WMI resolution**
**VINWIKI-11-IDENTITY_RESOLUTION** DESCRIBES **year resolution**
**VINWIKI-11-IDENTITY_RESOLUTION** DESCRIBES **OPSI corrupt-prefix finding**
**VINWIKI-11-IDENTITY_RESOLUTION** DESCRIBES **two-path engine resolution**
**VINWIKI-11-IDENTITY_RESOLUTION** DESCRIBES **cylinder-count fallback**
**vinlab.decoder.RobustVINDecoder._resolve_wmi** CONSUMES **WMI resolution**
**vinlab.decoder.RobustVINDecoder._resolve_year** CONSUMES **year resolution**
**vinlab.decoder.validate_vin_checksum** CONSUMES **_OPSI_CHECKSUM_CORRUPT_PREFIXES**
**vinlab.decoder.RobustVINDecoder._resolve_engine** CONSUMES **two-path engine resolution**
**vinlab.overlay.cylinder_heuristic.infer_cylinder** CONSUMES **cylinder-count fallback**
**vinlab.overlay.horizon.euro_to_horizon** CONSUMES **EuroEmissionCategory**
**vinlab.models.VinDNA.resolved_horizon** MAPS_TO **vinlab.models.Horizon**
**vinlab.models.VinDNA.rated_rpm** MAPS_TO **obdlab.schemas.dna_view.ObdLabDnaView.rated_rpm**
**wired.composition._build_obd_dna_view** CONSUMES **vinlab.models.VinDNA.rated_rpm**
**obdlab.core.pid_ingestion_validator.PIDIngestionValidator._check_dna_rpm** CONSUMES **obdlab.schemas.dna_view.ObdLabDnaView.rated_rpm**
**labs/vinlab/tests/unit/test_horizon.py::test_euro_to_horizon_matches_contract** VERIFIES **vinlab.overlay.horizon.euro_to_horizon**
**labs/vinlab/tests/unit/test_models.py::test_decode_known_engine_code_yields_rated_rpm** VERIFIES **vinlab.models.VinDNA.rated_rpm**
**labs/obdlab/tests/unit/test_pid_ingestion_validator.py DNA-RPM tests** VERIFIES **PIDIngestionValidator._check_dna_rpm**

## Core Entities

- **WMI resolution** - Standard and low-volume WMI lookup. Consumer: `vinlab.decoder.RobustVINDecoder._resolve_wmi`.
- **year resolution** - Position-10 model-year decoding, `L` as 1990, and unknown passthrough. Consumer: `vinlab.decoder.RobustVINDecoder._resolve_year`.
- **OPSI corrupt-prefix finding** - Closed `{3MZ, 3MD, 3MV}` checksum-bypass finding. Consumer: `vinlab.decoder.validate_vin_checksum`.
- **two-path engine resolution** - `BRAND_VDS` first, legacy `BRAND_POS8` fallback. Consumer: `vinlab.decoder.RobustVINDecoder._resolve_engine`.
- **cylinder-count fallback** - Brand rule then displacement-band last-resort inference. Consumer: `vinlab.overlay.cylinder_heuristic.infer_cylinder`.
- **euro_to_horizon** - Euro category to VIN horizon overlay. Consumer: `vinlab.overlay.horizon.euro_to_horizon`; tests in `labs/vinlab/tests/unit/test_horizon.py`.
- **VinDNA.rated_rpm** - DBS P14 rated-RPM output. Consumer: `wired.composition._build_obd_dna_view` -> `ObdLabDnaView.rated_rpm` -> `PIDIngestionValidator._check_dna_rpm`.

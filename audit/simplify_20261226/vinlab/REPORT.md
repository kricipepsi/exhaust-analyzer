# VINLab root-cause simplification at `8f9e66cfe1e6286e5be983554b961acf05d9e640`

**T-AUD-1294 · 2026-12-26 · `audit-T-AUD-fixes-20261211`**

**Census:** 36 items (14 proven, 22 unproven for removal). **Dissolved:** 11 by 6 groups, including 10 open VIN rows and one historical simplification. **Net lines:** −44, including −26 Python lines. **New false-healthy:** 0 in both corpus modes.

All six groups reproduced in a fresh process. The combined patch also passed the corpus check. These are proposed changes for Cowork review. The clone remains unchanged.

## Rulings

1. **ACCEPT G1 — Make the selected DNA mode authoritative.** An unticked decode must reach every lab as basic mode. Suppress unsupported specifications in the green decode message. The cost is losing the detailed engine summary there and VIN-specific metadata when the operator chooses basic mode. Lost alternative — maintain separate UI and diagnostic interpretations of the checkbox.

2. **ACCEPT G3 — Require corroboration for ambiguous model years.** The proposed change removes the demonstrated 1990s/2020s confusion and the documented non-year WMI interpretations. It moves 17 basic verdicts, including 11 additional abstentions. It also withholds some genuine older-car decodes. Lost alternative — accept the in-scope year whenever the code permits it.

3. **ACCEPT G6 — Let the mechanic declare an absent catalyst in every mode.** The known no-catalyst samples stop producing CF-004 and RM-005. The idle-only case still displays an optimal-health severity while abstaining. That presentation risk remains with the downstream verdict owner. Lost alternative — infer catalyst presence from a decoded year.

4. **ACCEPT G2 — Remove three contaminated identity associations.** Subaru GD706, Chrysler ACB6K and WMI `000` lose unsupported specifications. Generic diagnosis continues. Lost alternative — install replacement engine specifications without variant-level evidence.

5. **ACCEPT G4 — Demote unconfirmed air-metering equipment.** The current heuristic remains available internally, but an inferred MAF/MAP pair cannot earn HIGH confidence. The cost is fewer full-mode cars. Lost alternative — silently present guessed hardware as confirmed equipment.

6. **ACCEPT G5 — Apply the VDS ambiguity rule once.** Preserve position-8 compatibility for alternate datasets while removing the duplicate decision. Lost alternative — delete the entire fallback despite the existing builder and alternate-data consumer.

**DISPUTE:** `tools/vref_manual_overrides.yaml:787,999` treats the 5FR upstream sensor as narrowband and the EJ20 family as wideband across its covered years. Sensor technology depends on the specific application and year. The available local evidence does not settle those assignments. **NEEDS SOURCE.**

**DISPUTE:** `decoder.py:404` derives two diagnostic banks from a BOXER configuration. Opposed cylinders alone do not establish independently monitored exhaust banks. **NEEDS SOURCE** for the relevant EJ20 applications.

## Baseline

| Measurement | Result |
|---|---:|
| Runtime Python files | 11 |
| Runtime physical lines / source lines | 1,974 / 1,202 |
| Non-test Python including tools | 43 files, 9,275 physical lines, 6,559 source lines |
| WMI entries | 13,384 |
| Model-year entries | 31 |
| Full VDS entries | 12,987 |
| Position-8 entries | 0 |
| `engine_ref` entries | 1,308 |
| Runtime JSON rules | 0 |
| Runtime ordered-comparison expressions | 28, containing 37 comparison operators |
| Viable petrol cases | 293 |
| Cases with all five idle gas readings | 293 |
| Corpus executions per baseline or candidate | 586 |
| Baseline exceptions | 0 |
| Baseline right-family BASIC / FULL | 238 / 235 |
| Baseline false-healthy | 0 |

The threshold measurement counts ordered comparisons in the Python AST. VINLab has no separate runtime threshold registry.

### Complexity and patch history

Radon complexity at C or worse, measured using the installed `radon.complexity.cc_visit` API.

| Runtime location | CC |
|---|---:|
| `decoder.py:577` `decode_vin_payload` | 25 |
| `decoder.py:322` `_apply_vref_techmask` | 22 |
| `overlay/cylinder_heuristic.py:108` `_infer_bmw` | 17 |
| `decoder.py:813` `_resolve_engine` | 14 |
| `decoder.py:219` `__init__` | 11 |
| `decoder.py:522` `_derive_air_metering` | 11 |
| `decoder.py:211` `RobustVINDecoder`, class aggregate | 11 |

| File | `T-AUD-` markers | Distinct rows |
|---|---:|---|
| `decoder.py` | 4 | 257, 858, 1034 |
| `models.py` | 3 | 773 |
| `overlay/cylinder_heuristic.py` | 4 | 213, 214, 415 |
| `overlay/switches.py` | 1 | 704 |
| `tools/tecdoc_ktype_bridge.py` | 1 | 732 |

The census consolidates repeated markers for the same historical row. The four confirm files contained no additional VIN-specific finding.

## Groups

All paths below are relative to `repo/`.

| Group | Class | Cause | Members | Removal | Probes | v7 moved BASIC / FULL | New FH | pytest | Net lines |
|---|---|---|---|---|---|---:|---:|---|---:|
| G1 | DUPLICATE-OWNER | `apps/ui/ui_payload.py:1071,1106`, `app.py:338` | 1204, 1205 | Reuse existing HIGH gate | PASS | 0 / 0 | 0 | NOT RUN | −8 |
| G2 | UNSOURCED-EDGE | `vds_engine_map.csv:2054,10098`, `wmi.csv:2` | 1214, 1215, 1216 | Delete entries | PASS | 0 / 0 | 0 | NOT RUN | −3 |
| G3 | UNKNOWN-AS-VALUE | `decoder.py:608,648,909,917`, wiki §§10.5–10.7 | 1203, 1207, 1211 | Reuse H2 and reference window | PASS | 17 / 0 | 0 | NOT RUN | −12 |
| G4 | UNKNOWN-AS-VALUE | `decoder.py:530–552,715` | 1217 | Reuse confidence downgrade | PASS | 0 / 0 | 0 | NOT RUN | −1 |
| G5 | PATCH-BRANCH | `decoder.py:843–870` | Astra V02 | Consolidate | PASS | 0 / 0 | 0 | NOT RUN | −13 |
| G6 | DUPLICATE-OWNER | `app.py:408–427`, `ui_payload.py:1116` | 1208 | Move existing override | PASS | 0 / 0 | 0 | NOT RUN | −7 |
| **Combined** | | | **11** | | **PASS** | **17 / 0** | **0** | **NOT RUN** | **−44** |

### Shared in-memory probe harness

All Python runs used `PYTHONDONTWRITEBYTECODE=1` and `C:/4DApp/.venv/Scripts/python.exe -B -`. The following common harness and group-specific fragments reproduce the measurement approach. The diffs are zero-context unified diffs against the baseline SHA.

```python
import sys, csv, ast, textwrap, copy, functools, yaml
import collections as C
from pathlib import Path
from unittest.mock import patch, MagicMock
from contextlib import ExitStack

root = "C:/4DApp/repo"
sys.path[:0] = [
    "C:/4DApp/recheck/scratch/base1224",
    "C:/4DApp/recheck/scratch/vinlab_opus",
]
sys.argv = ["-", root]
import tree
tree.use(root)

import fullbase as fb, v_form as F, ui_payload as u
import vinlab as lab, vinlab.decoder as dm
import load_corpus as lc
from wired import composition as c

D = lab._get_decoder(lab._DEFAULT_DATA_DIR)
Dec = type(D)
tree.check(root)

# Cache only the parsed YAML. Every consumer gets a separate copy.
parse = functools.lru_cache(None)(yaml.safe_load)
def cached(x):
    return copy.deepcopy(parse(x.read() if hasattr(x, "read") else x))
yaml.safe_load = cached

def source(p):
    return Path(p).read_text(encoding="utf8")

decoder = source(dm.__file__)
ui = source(u.__file__)
app = source(root + "/apps/ui/app.py")

def edit(s, *changes):
    lines = s.splitlines(True)
    for a, b, replacement in sorted(changes, reverse=True):
        lines[a-1:b] = [replacement + "\n"] if replacement else []
    return "".join(lines)

def replace(s, owner, name):
    node = next(n for n in ast.walk(ast.parse(s))
                if isinstance(n, ast.FunctionDef) and n.name == name)
    ns = {}
    body = ast.get_source_segment(s, node)
    exec("from __future__ import annotations\n" + body,
         vars(dm if owner is Dec else u), ns)
    return patch.object(owner, name, ns[name])

empty = {f"gas_{k}_high": None
         for k in ("hc", "co", "co2", "o2", "nox")}
eg = dict(gas_hc=100, gas_co=.2, gas_co2=14., gas_o2=.8,
          gas_nox=30, gas_lambda_measured=1.03, **empty)

def diag(v, extra={}, on=False):
    mode = F.car(v)[0] if on else dict(
        vin=v, dna_module=True, use_decoded_dna=False,
        vin_confidence="NONE")
    w = {**fb.PART, **mode, **extra}
    assert not u.validate_widgets(w)
    p = u.build_diagnose_payload(w)
    try:
        d = c.diagnose(p)
    except Exception as e:
        return (type(e).__name__,)
    x = d.diagnostic_verdict
    return (d.execution_meta.vin_confidence, x.fault_code,
            x.confidence_score, x.abstained,
            d.performance_analytics.severity_level,
            d.performance_analytics.catalyst_efficiency_index_pct)

def panel(s, v, tick=False):
    st = MagicMock()
    st.text_input.return_value = v
    st.checkbox.side_effect = lambda label, **kw: (
        tick if "catalyst" in label.lower() else False)
    st.columns.return_value = (MagicMock(), MagicMock())
    st.selectbox.return_value = next(iter(u.UPSTREAM_O2_BASIC_CHOICES))
    env = dict(st=st, dna_module=True, decode_vehicle=c.decode_vehicle)
    for k in ("FIELD_HELP", "PID13_SENSOR_KEYS",
              "UPSTREAM_O2_BASIC_CHOICES", "UPSTREAM_O2_OVERRIDE_CHOICES",
              "derive_pid13_o2_gates", "OUT_OF_ERA_NOTICE"):
        env[k] = getattr(u, k)
    fragment = s[s.index("    dna = None"):
                 s.index("    # Context expanders")]
    exec(textwrap.dedent(fragment), env)
    return (st.success.call_args.args[0] if st.success.called else "-",
            env["de_cat_override"])
```

Corpus and comparison logic copied in-process from `v7_impact.py` and `v7_diff.py`.

```python
modes = {"BASIC": None, "FULL_CITROEN10": "VF7SA5FR8AW511081"}
rows = [r for r in csv.DictReader(open(
    root + "/apps/wired/v7/data/cases_petrol_v7.csv",
    encoding="utf-8", newline="")) if r["tag"] == "viable"]

def corpus():
    out = {}
    for r in rows:
        for m, vin in modes.items():
            p = lc.row_to_raw_inputs(r)
            if vin:
                p["vin"] = vin
            try:
                d = c.diagnose(p)
                v = d.diagnostic_verdict
                y = (v.fault_code, bool(v.abstained),
                     str(d.performance_analytics.severity_level),
                     getattr(v, "fault_family", None),
                     round(float(v.confidence_score), 3))
            except Exception as e:
                y = ("EXC", True, type(e).__name__, None, 0)
            out[m, r["case_id"]] = (*y, r["expected_fault_family"])
    tree.check(root)
    return out

def compare(b, a):
    def green(v):
        return (v[2].endswith("OPTIMAL_HEALTH") and
                v[0] in ("NF-001", "NF-002", "OPTIMAL_HEALTH"))
    for m in modes:
        pairs = [(b[k], v) for k, v in a.items() if k[0] == m]
        moved = [y[-1] for x, y in pairs if x[:2] != y[:2]]
        print(m, len(pairs), dict(C.Counter(moved)),
              "new FH", sum(y[-1] != "no_fault" and green(y)
                            and not green(x) for x, y in pairs),
              "new abstentions", sum(not x[1] and y[1]
                                     for x, y in pairs),
              "right family", sum(y[3] == y[5] for x, y in pairs),
              "exceptions", sum(y[0] == "EXC" for x, y in pairs))

base = corpus()
```

Each candidate was installed separately, measured and restored through `patch` contexts. The script checked that the member output returned to baseline after restoration.

### G1 — One owner for decoded mode

**ACCEPT · T-AUD-1204, T-AUD-1205**

The decision at `ui_payload.py:1071` retains the VIN irrespective of the subsequent HIGH gate. `composition.py:177–195` consequently re-decodes an unticked vehicle. Separately, `app.py:338–342` formats defaults before checking confidence.

#### Diff G1

```diff
--- a/apps/ui/app.py
+++ b/apps/ui/app.py
@@ -338,5 +337,0 @@
-                    st.success(
-                        f"Decoded: {dna.make} {dna.model_year or ''} "
-                        f"{dna.engine_displacement_liters}L {dna.cylinder_count}cyl "
-                        f"{dna.induction_type} {dna.fuel_delivery_type}"
-                    )
@@ -343,0 +339 @@
+                        st.success(f"Decoded: {dna.make} {dna.model_year}")
@@ -348 +343,0 @@
-                        use_decoded_dna = False
--- a/apps/ui/ui_payload.py
+++ b/apps/ui/ui_payload.py
@@ -1068,5 +1067,0 @@
-    # 1. VIN
-    # Always present in raw_inputs per composition.py, defaults to fallback
-    vin = str(widgets.get("vin") or "").strip().upper()
-    raw_inputs["vin"] = vin if vin else "UNKNOWNVIN0000000"
-
@@ -1111,0 +1107 @@
+        raw_inputs["vin"] = str(widgets.get("vin") or "").strip().upper()
@@ -1119,0 +1116 @@
+        raw_inputs["vin"] = "UNKNOWNVIN0000000"
```

#### Member probe

```python
app1 = edit(app, (338, 343,
    '                    if dna.confidence.value == "HIGH":\n'
    '                        st.success(f"Decoded: {dna.make} {dna.model_year}")'),
    (348, 348, ""))
u1 = edit(ui, (1068, 1072, ""),
    (1112, 1111,
     '        raw_inputs["vin"] = str(widgets.get("vin") or "").strip().upper()'),
    (1120, 1119, '        raw_inputs["vin"] = "UNKNOWNVIN0000000"'))

def g1(s):
    for v in ("SCFBF03B27GC05765", "WVWZZZ1KZ9W500696",
              "WVWZZZ3BZXP123456", "VF7SA5FR8AW511081"):
        print(v, panel(s, v)[0])
    for v in ("JF1GG9LK43G020691", "SHHFK274Z6U123456", ""):
        print(v, diag(v), diag(v, eg),
              diag(v, dict(obd_engine_rpm=6700)))
    print("checked", diag("JF1GG9LK43G020691", on=True))

g1(app)
with replace(u1, u, "build_diagnose_payload"):
    g1(app1)
    compare(base, corpus())
```

#### Measured output

| Probe | Baseline | Patched |
|---|---|---|
| Aston Martin 2007 NONE | Green `0.0L 0cyl NATURALLY_ASPIRATED PORT_INJECTION` | No green message |
| Golf 2009 PARTIAL | Same zero/default specifications | No green message |
| Passat 1999 PARTIAL | Same zero/default specifications | No green message |
| Citroën 2010 HIGH | Detailed decode | `Decoded: CITROEN 2010` |
| Unticked Subaru / Honda | HIGH, NF-001 .93, catalyst 74.9% | NONE, NF-001 .93, catalyst N/A |
| Unticked Subaru / Honda, EGR sample | MF-008 .90 | Abstained, NOT_ASSESSED |
| Unticked Subaru / Honda, 6,700 rpm | `PIDValidationError` | NONE, NF-001 |
| Checked Subaru | HIGH, NF-001 .93, catalyst 74.9% | Unchanged |

The no-VIN control matched the patched unticked results. The EGR sample no longer receives the rejected VIN's equipment assertion.

**v7:** 0 moves, both modes. **New FH:** 0. **Radon:** payload builder 113 → 112. **Net:** −8.

---

### G2 — Remove unsupported lookup associations

**ACCEPT · T-AUD-1214, T-AUD-1215, T-AUD-1216**

The source of the wrong value is the selected registry entry. Additional decoder branches would preserve the bad associations.

Primary evidence came from the petrol records in `D:/4DLab/4DLabV2/DBS/OPSI_podatki_reg._vozilih_30.06.2023/Nio_vozila_3.csv`.

| VIN | Registry evidence | Baseline |
|---|---|---|
| `JF1GD70635L506644` | Subaru Impreza WRX, EJ25, 2,457 cc | HIGH EJ20, 1.994 L |
| `1C3ACB6K08N292221` | Chrysler Sebring, K, 2,360 cc | PARTIAL 3.7 L |
| `000000127A2819095` | Fiat 127, 903 cc, registered 1979 | PARTIAL Volkswagen 2010, 0.8 L |

The direct petrol-only registry scan also found 33 Chrysler `1C3ACB6K` records at 2,360 cc. The deletion is restricted to Chrysler, leaving the Dodge and Lancia associations untouched.

#### Diff G2

```diff
--- a/labs/vinlab/vinlab/data/vds_engine_map.csv
+++ b/labs/vinlab/vinlab/data/vds_engine_map.csv
@@ -2054 +2053,0 @@
-CHRYSLER,ACB6K,,K,3.7,4,,PORT_INJECTION,1.000
@@ -10098 +10096,0 @@
-SUBARU,GD706,,EJ20,2.0,4,,PORT_INJECTION,1.000
--- a/labs/vinlab/vinlab/data/wmi.csv
+++ b/labs/vinlab/vinlab/data/wmi.csv
@@ -2 +1,0 @@
-000,VOLKSWAGEN,,modern
```

#### Member probe

```python
from comlab.core.lab_pipeline_aggregator import LabPipelineAggregator as A

def g2():
    old = A.process
    def spy(self, request):
        m = request.metadata
        print(m.vin_confidence, m.engine_displacement_liters)
        return old(self, request)
    with patch.object(A, "process", spy):
        for v in ("JF1GD70635L506644", "1C3ACB6K08N292221",
                  "000000127A2819095"):
            print(F.car(v)[1], diag(v, on=True)[:2])

g2()
with ExitStack() as stack:
    for index, keys in (
        (D.vds_full_index, ["SUBARU_GD706", "CHRYSLER_ACB6K"]),
        (D.vds_full_exact_index, ["SUBARU_GD706", "CHRYSLER_ACB6K"]),
        (D.wmi_index, ["000"])):
        stack.enter_context(patch.dict(index))
        for key in keys:
            del index[key]
    g2()
    compare(base, corpus())
```

#### Measured output

| Vehicle | COMLab before | COMLab after | Diagnosis after |
|---|---|---|---|
| Subaru | HIGH, 1.994 | NONE, `None` | NF-001 |
| Chrysler | PARTIAL, 3.7 | NONE, `None` | NF-001 |
| Placeholder Fiat | PARTIAL, 0.8 | NONE, `None` | NF-001 |

The first two decodes retain their manufacturer and year but lose the engine association. The placeholder WMI raises `VINDecodeError`, which wired handles through generic diagnosis.

**v7:** 0 moves, both modes. **New FH:** 0. **Radon:** unchanged. **Net:** −3.

**Remaining cost:** The data builder could regenerate these entries. The measured removal applies to shipped data. Cowork should retain these examples as builder regression fixtures.

---

### G3 — Treat unresolved model years as unknown

**ACCEPT · T-AUD-1203, T-AUD-1207, T-AUD-1211**

`_resolve_year` chooses the in-scope candidate. The year table ends at 2020, and the absence of other calendar-year candidates does not establish that the older year is correct.

Reuse the existing engine-reference window. Reject unresolved cyclic codes through the existing `YearOutOfScopeError` path. Extend the existing manufacturer-position interpretation to the WMIs already established by the audit.

The three additional runtime lines are justified by the distinct ambiguity decisions. Removing the obsolete `year_flag` consumer and correcting the scope documentation yields a net reduction.

#### Diff G3

```diff
--- a/labs/vinlab/vinlab/decoder.py
+++ b/labs/vinlab/vinlab/decoder.py
@@ -608 +608 @@
-        model_year, year_flag = self._resolve_year(vin, wmi_record)
+        model_year, _ = self._resolve_year(vin, wmi_record)
@@ -619,2 +618,0 @@
-        if year_flag:
-            conf_flags.append(year_flag)
@@ -653,0 +652,3 @@
+
+        if db_row is None and vin[9] in "LMNPRSTA":
+            raise YearOutOfScopeError("Unresolved model-year cycle")
@@ -909 +910,3 @@
-        if year_char in _YEAR_PASSTHROUGH:
+        if year_char in _YEAR_PASSTHROUGH or vin[:3] in {"VF1", "WF0", "UU1"}:
+            return None, None
+        if vin[:3] in {"VF3", "VF7"} and year_char.isdigit():
--- a/labs/vinlab/wiki/10_decode_scope_rules.md
+++ b/labs/vinlab/wiki/10_decode_scope_rules.md
@@ -141,13 +141,4 @@
-VINLab supports model years **1990 through 2010 inclusive**. When a year is
-resolved (see page 11 for *how*), a value outside that closed window raises
-`VINDecodeError("Year out of supported scope 1990-2010")`.
-
-```
-if model_year is not None and not _YEAR_MIN <= model_year <= _YEAR_MAX:     # 1990, 2010
-    raise VINDecodeError(f"Year out of supported scope {_YEAR_MIN}-{_YEAR_MAX}")     # decoder.py
-```
-
-The window is the project scope (`repo/labs/comlab/wiki/04_horizon_eras.md:54`:
-petrol 1990–2010, Euro 1–5), not a VINLab-owned choice. Note the guard fires only
-when the year is **known** — an unresolved year (next section) is *unknown, not
-out of scope*, and is allowed through with reduced confidence.
+VINLab requires a resolved year in **1990 through 2010 inclusive**.
+Unknown and out-of-range years raise `YearOutOfScopeError`, a subclass of
+`VINDecodeError`. Wired continues in basic mode. For codes L, M, N, P, R, S, T
+and A, the applied engine reference must cover the proposed year.
@@ -157,5 +148,4 @@
-## 10.6 Year passthrough — unknown is not an error {#RULE_YEAR_PASSTHROUGH}
-
-Three position-10 characters are treated as **placeholders, not years**: when
-`vin[9]` is one of these, the decoder returns `model_year = None` (and no
-confidence flag from this step) rather than rejecting the VIN:
+## 10.6 Unknown year and basic mode {#RULE_YEAR_PASSTHROUGH}
+
+For the following characters at position 10, `_resolve_year` returns
+`(None, None)`. The public decoder then applies H2.
@@ -167,7 +157,2 @@
-`U` and `Z` are excluded from the SAE J853 year alphabet, and `0` is unused;
-manufacturers assign them to non-year-coded market variants. Distinguishing
-*unknown* (`None`, allowed) from *out-of-scope* (a real year outside 1990–2010,
-rejected by §10.5) is deliberate — it keeps a decodable VIN with an unstamped year
-in scope at `PARTIAL`/`HIGH` rather than throwing it away. The downstream
-confidence grade is page-04 / VIN_VOCABULARY territory; this page only owns the
-passthrough set itself.
+VF1, WF0 and UU1 also give unknown year. VF3 and VF7 do so when
+position 10 is a digit.
@@ -198 +183 @@
-| Year out of [1990, 2010] | `VINDecodeError` | Model year out of supported scope (H2) |
+| Year unknown or outside [1990, 2010] | `YearOutOfScopeError` | Basic mode (H2) |
```

#### Member probe

```python
yr = edit(decoder,
    (608, 608, "        model_year, _ = self._resolve_year(vin, wmi_record)"),
    (619, 620, ""),
    (655, 654,
     '        if db_row is None and vin[9] in "LMNPRSTA":\n'
     '            raise YearOutOfScopeError("Unresolved model-year cycle")\n'),
    (909, 909,
     '        if year_char in _YEAR_PASSTHROUGH or vin[:3] in {"VF1", "WF0", "UU1"}:\n'
     '            return None, None\n'
     '        if vin[:3] in {"VF3", "VF7"} and year_char.isdigit():'))

def g3():
    vehicles = [
        "WVGZZZC1ZMY123456", "1FA6P8TH2L5136357",
        "WVWZZZCDZLW013057", "SCAZS0000ACH01449",
        "VF1RFE00269123456", "VF7S0CDZF56123456",
        "VF7MFLFXF65123456", "WVWZZZ1GZMW123456",
        "VF7SA5FR8AW511081", "WF06XXGCC6JJ50859",
        "UU10SDCV559271298", "VF31CHDZ250889007",
    ] + ["JF1GG9LK4" + x + "G020691" for x in "0UZ"]
    for v in vehicles:
        print(v, F.car(v)[1], diag(v, on=True)[:2])
    print("T-Cross", diag(vehicles[0], {"obd_upstream_o2_val": .65}, True))

g3()
with replace(yr, Dec, "decode_vin_payload"), \
     replace(yr, Dec, "_resolve_year"):
    g3()
    compare(base, corpus())
```

#### Measured output

| Probe | Before | After |
|---|---|---|
| T-Cross 2021 | 1991 LEGACY, SF-001 .95 at .65 V | Unknown, basic, abstained |
| Mustang registered 2020 | 1990 PARTIAL | Unknown, basic |
| Golf registered 2020 | 1990 PARTIAL | Unknown, basic |
| Rolls-Royce registered 1981 | 2010 PARTIAL | Unknown, basic |
| Kadjar VF1 | 2006 PARTIAL | Unknown, basic |
| WF0 / UU1 registry exemplars | 2006 / 2005 | Unknown, basic |
| VF3 digit exemplar | 2005 | Unknown, basic |
| Saxo / Berlingo VF7 digit | 2005, 3 cylinders / 2006, 6 cylinders | Unknown, basic |
| Golf 1991, engine 2G reference 1986–1995 | 1991 PARTIAL | Retained |
| Citroën 5FR, letter A, reference 2010–2015 | 2010 HIGH | Retained |
| Position 10 `0`, `U`, `Z` | `YearOutOfScopeError` | Same, documentation aligned |

OPSI petrol records directly confirmed the Mustang, Golf and Rolls-Royce registration years.

**Registry cost check.** I also streamed the existing three registry extracts, selecting petrol HIGH/PARTIAL decodes and comparing the proposed reference-window decision with registration year. Registration is a proxy for plausibility, not a model-year authority.

| Cyclic code population outside the separately guarded WMIs | Withheld, registration within five years | Withheld, registration farther away |
|---|---:|---:|
| L–T | 3,885 | 45,904 |
| A | 5,948 | 181 |

The five-year split is descriptive only. It is not a proposed production threshold. The A restriction is particularly costly. It protects the documented earlier-cycle case while also withholding plausible 2010 vehicles without a covering reference.

#### Corpus movement

Every move came from `WBA4W9C5ZLYYYYYYY`, which supplies 238 of the 293 BASIC cases. Its former LEGACY interpretation becomes generic basic operation.

| Expected family | Moved |
|---|---:|
| `ecu_fault` | 4 |
| `sensor_fault` | 3 |
| `no_fault` | 3 |
| `rich_mixture` | 2 |
| `catalyst_failure` | 2 |
| `mechanical_wear` | 1 |
| `cam_timing` | 1 |
| `misfire` | 1 |
| **Total** | **17** |

| Verdict transition | Count |
|---|---:|
| EF-001 → EF-001 abstained | 3 |
| SF-001 → OPTIMAL_HEALTH abstained | 6 |
| SF-002 → OPTIMAL_HEALTH abstained | 1 |
| SF-002 → SF-008 abstained | 1 |
| SF-001 → CF-004 | 1 |
| EF-001 abstained → MF-002 | 1 |
| MF-001 abstained → MF-001 | 1 |
| CT-007 abstained → CT-007 | 1 |
| SF-001 → CF-001 | 1 |
| CF-001 abstained → CF-001 | 1 |

Only two of the moved `OPTIMAL_HEALTH` results had optimal-health severity. Both had expected family `no_fault`. The remaining moved results with that code had `NOT_ASSESSED` severity.

**v7:** BASIC 17 moves, 11 newly abstained, right-family 238 → 238. FULL 0 moves, right-family 235 → 235. **New FH:** 0. **Radon:** decode 25 → 26, year resolver 8 → 11. **Net:** +3 Python, −15 documentation, −12 total.

---

### G4 — Lower confidence when air-metering evidence is absent

**ACCEPT · T-AUD-1217**

The decoder recognises the source's injected-engine `0/0` sensor pair as missing evidence, subsequently derives MAF and MAP values, and awards HIGH confidence. The shipped reference contains 68 `0/0` pairs and 1,236 `NULL/NULL` pairs.

The smallest compatible change is to use the existing confidence mechanism. It preserves current consumers and avoids asserting a new sensor architecture.

#### Diff G4

```diff
--- a/labs/vinlab/vinlab/decoder.py
+++ b/labs/vinlab/vinlab/decoder.py
@@ -535,4 +535 @@
-        if (
-            db_maf is not None and db_map is not None and not db_maf and not db_map
-            and fuel_delivery_type != FuelDeliveryType.CARBURETOR
-        ):
+        if db_maf == db_map == 0 and fuel_delivery_type != FuelDeliveryType.CARBURETOR:
@@ -714,0 +712,2 @@
+        if not (db_dict.get("has_maf") or db_dict.get("has_map")):
+            conf_flags.append("air_metering_unconfirmed")
```

#### Member probe

```python
air = edit(decoder,
    (535, 538,
     "        if db_maf == db_map == 0 and fuel_delivery_type != FuelDeliveryType.CARBURETOR:"),
    (715, 714,
     '        if not (db_dict.get("has_maf") or db_dict.get("has_map")):\n'
     '            conf_flags.append("air_metering_unconfirmed")'))

def g4():
    for v in ("SHHFN14408U006350", "WBANE5350A1234567",
              "VF7SA5FR8AW511081", "JF1GG9LK43G020691"):
        d = lab.decode(v)
        w = F.car(v)[0]
        print(v, d.air_metering_strategy.value, d.confidence.value,
              w.get("active_has_maf_sensor", False), diag(v, on=True)[:2])

g4()
with replace(air, Dec, "_derive_air_metering"), \
     replace(air, Dec, "decode_vin_payload"):
    g4()
    compare(base, corpus())
```

#### Measured output

| Vehicle | Source MAF/MAP | Before | After |
|---|---|---|---|
| Honda R18A2 | 0/0 | HIGH, MAF control active | PARTIAL, MAF control inactive |
| BMW N52B30 | 0/0 | HIGH, MAF control active | PARTIAL, MAF control inactive |
| Citroën 5FR | 0/1 | HIGH, MAP only | Unchanged |
| Subaru EJ20 | 1/0 | HIGH, MAF only | Unchanged |

The internal Honda/BMW strategy remains `DUAL_MAF_MAP_CROSSCHECK`. Its status becomes inferred. With G1 installed, both reach diagnosis as NONE when the form operates in basic mode.

**v7:** 0 moves, both modes. **New FH:** 0. **Radon:** metering 11 → 8, decode 25 → 27. **Net:** −1.

**Remaining limitation:** A consumer that reads the inferred sensor booleans while ignoring confidence can still misuse them. A fully nullable architecture requires a separate consumer review.

---

### G5 — One VDS ambiguity decision

**ACCEPT · Astra V02 / Opus simplification**

There are zero shipped position-8 entries. The builder still has `_pass_c_pos8_legacy`, and `tests/unit/test_decoder.py:198–209` explicitly exercises the fallback.

The duplicate parse, threshold test, exception handler and return can be removed without deleting that capability.

#### Diff G5

```diff
--- a/labs/vinlab/vinlab/decoder.py
+++ b/labs/vinlab/vinlab/decoder.py
@@ -842,0 +843,4 @@
+        if row is None:
+            row = self.vds_pos8_exact_index.get(f"{exact_brand}_{pos_8_char}")
+            if row is None:
+                row = self.vds_pos8_index.get(f"{folded_brand}_{pos_8_char}")
@@ -854,17 +857,0 @@
-
-        # Path B — legacy single-character position-8 fallback
-        if pos_8_char:
-            row = self.vds_pos8_exact_index.get(f"{exact_brand}_{pos_8_char}")
-            if row is None:
-                row = self.vds_pos8_index.get(f"{folded_brand}_{pos_8_char}")
-            if row is not None:
-                # Check ambiguity flag from majority_share column
-                ms_raw = row.get("majority_share", "").strip()
-                if ms_raw:
-                    try:
-                        ms = float(ms_raw)
-                        if ms < 0.70:  # wiki: 11_engine_resolution.md §11.7 — threshold from ENG-1 majority-share distribution (median ~0.71)
-                            conf_flags.append("vds_engine_ambiguous")
-                    except ValueError:
-                        pass
-                return dict(row)
```

#### Member probe

```python
import hashlib

share = edit(decoder,
    (843, 842,
     '        if row is None:\n'
     '            row = self.vds_pos8_exact_index.get(f"{exact_brand}_{pos_8_char}")\n'
     '            if row is None:\n'
     '                row = self.vds_pos8_index.get(f"{folded_brand}_{pos_8_char}")'),
    (855, 871, ""))

def g5():
    counts = C.Counter()
    h = hashlib.sha256()
    for r in D.vds_full_exact_index.values():
        flags = []
        z = D._resolve_engine("XXX" + r["vds_full"] + "0"*9,
                              r["brand"], flags)
        counts[tuple(flags)] += 1
        h.update(repr((z, flags)).encode())
    print(len(D.vds_pos8_exact_index), counts, h.hexdigest()[:16])
    with patch.dict(D.vds_pos8_exact_index,
                    {"RENAULT_C": {"engine_code": "D4F-POS8"}}):
        print(D._resolve_engine("VF1ZZZZCZ2ZZZZZZZ", "Renault", []))

g5()
with replace(share, Dec, "_resolve_engine"):
    g5()
    compare(base, corpus())
```

The exhaustive function-level parity check exercises the supplied registry. The alternate-data check reuses the existing test fixture's key and vehicle. Neither is counted as a new field finding.

#### Measured output

```text
                             Before               After
Full VDS entries             12987                12987
Position-8 entries           0                    0
No ambiguity flag            11500                11500
Ambiguity flag               1487                 1487
Result digest                57842f3bdf95b5d7     57842f3bdf95b5d7
Alternate position-8         D4F-POS8             D4F-POS8
```

**v7:** 0 moves, both modes. **New FH:** 0. **Radon:** `_resolve_engine` 14 → 10. **Net:** −13.

This is the strongest pure subtraction in the lab.

---

### G6 — Independent catalyst override

**ACCEPT · T-AUD-1208**

The form and payload both restrict the de-cat choice to HIGH. Wired already understands `overrides["de_cat"]` at `composition.py:205–208`. The three assignments to `active_has_catalyst` have no subsequent consumer in `app.py`.

#### Diff G6

```diff
--- a/apps/ui/app.py
+++ b/apps/ui/app.py
@@ -392 +391,0 @@
-        active_has_catalyst = dna.emissions.has_catalyst
@@ -403 +401,0 @@
-        active_has_catalyst = True
@@ -408 +406 @@
-    de_cat_override = False
+    de_cat_override = st.checkbox("No catalyst fitted", value=False, help=FIELD_HELP["override_de_cat"].get_tooltip())
@@ -421 +418,0 @@
-            de_cat_override = st.checkbox("De-catted vehicle", value=False, help=FIELD_HELP["override_de_cat"].get_tooltip())
@@ -426,2 +422,0 @@
-            if de_cat_override:
-                active_has_catalyst = False
--- a/apps/ui/ui_payload.py
+++ b/apps/ui/ui_payload.py
@@ -240 +240 @@
-        explanation="Flags the vehicle as having its catalytic converter physically removed.",
+        explanation="Check only if the vehicle has no catalytic converter fitted.",
@@ -1115,4 +1114,0 @@
-
-        if widgets.get("override_de_cat"):
-            overrides["de_cat"] = True
-
@@ -1125,0 +1122,2 @@
+    if widgets.get("override_de_cat"):
+        overrides["de_cat"] = True
```

#### Member probe

```python
app6 = edit(app, (392, 392, ""), (403, 403, ""),
    (408, 408,
     '    de_cat_override = st.checkbox("No catalyst fitted", value=False, help=FIELD_HELP["override_de_cat"].get_tooltip())'),
    (421, 421, ""), (426, 427, ""))
u6 = edit(ui,
    (240, 240,
     '        explanation="Check only if the vehicle has no catalytic converter fitted.",'),
    (1115, 1118, ""),
    (1126, 1125,
     '    if widgets.get("override_de_cat"):\n'
     '        overrides["de_cat"] = True'))

def g6(s):
    high = dict(gas_hc_high=95, gas_co_high=.6, gas_co2_high=14.4,
                gas_o2_high=.4, gas_nox_high=80)
    for v in ("", "WVWZZZ1GZMW123456"):
        _, tick = panel(s, v, True)
        for readings in (empty, high):
            for value in (False, tick):
                sample = dict(gas_hc=110, gas_co=.7, gas_co2=14.2,
                              gas_o2=.5, gas_nox=60,
                              gas_lambda_measured=.99,
                              override_de_cat=value, **readings)
                print(v, value, diag(v, sample)[1:5])

g6(app)
with replace(u6, u, "build_diagnose_payload"):
    g6(app6)
    compare(base, corpus())
```

#### Measured output

The blank VIN and 1991 Golf produced identical results.

| Sample | Baseline | Patched unchecked | Patched checked |
|---|---|---|---|
| Idle five-gas | CF-004 .80 | CF-004 .80 | OPTIMAL_HEALTH, abstained, optimal severity |
| Idle plus 2,500 rpm | RM-005 .90 | RM-005 .90 | OPTIMAL_HEALTH, abstained, NOT_ASSESSED |

The new checkbox was available in both basic-mode probes. The known absent-catalyst input reaches the existing override consumer.

**v7:** 0 moves, both modes. **New FH:** 0. **Radon:** named functions unchanged. **Net:** −7.

**Safety qualification:** The supplied no-catalyst sample represents the audit's healthy control. A green abstention on that sample does not establish safety for every faulty, catalyst-free vehicle. The v7 runner does not set this new checkbox.

## Stage 4 self-check

The baseline, member probes and isolated corpus comparisons were repeated in a fresh Python process. All result digests reproduced.

| Group | Member digest before | Member digest after | Corpus digest after |
|---|---|---|---|
| Baseline | — | — | `61d1fe4922a1` |
| G1 | `7a31b16f858c` | `35ddab649f24` | `61d1fe4922a1` |
| G2 | `01f39da43edf` | `168ab55c0ea9` | `61d1fe4922a1` |
| G3 | `282996ef53be` | `2c751af73fa1` | `7d52dcc9e733` |
| G4 | `30dc59d1a769` | `3e8c1dde9622` | `61d1fe4922a1` |
| G5 | `0dbffb4f5979` | `0dbffb4f5979` | `61d1fe4922a1` |
| G6 | `5d91d0adcbf1` | `6b3c33edaeba` | `61d1fe4922a1` |

The tree check reported 78 loaded modules within the selected clone.

### Combined result

| Metric | Baseline | Combined |
|---|---:|---:|
| BASIC right family | 238 | 238 |
| FULL right family | 235 | 235 |
| BASIC verdicts moved | — | 17 |
| FULL verdicts moved | — | 0 |
| New false-healthy | — | **0** |
| Exceptions | 0 | 0 |
| Python lines | — | −26 |
| CSV lines | — | −3 |
| Documentation lines | — | −15 |
| Explicit `if` / conditional expressions | — | −3 |

Combined runtime complexity changes were `_derive_air_metering` 11 → 8, `decode_vin_payload` 25 → 28, `_resolve_engine` 14 → 10 and `_resolve_year` 8 → 11. The UI payload builder falls from 113 to 112.

The aggregate complexity reduction is modest. The year and air-metering decisions concentrate more responsibility in `decode_vin_payload`. G5 provides the largest independent complexity reduction.

## Edge cases with no group

The census distinguishes an observed contradiction from a demonstrated correct replacement. A reproduced outcome alone does not establish what hardware the vehicle actually carries.

### Remaining open VIN rows

| Row | Decisive evidence | Disposition |
|---|---|---|
| T-AUD-1206 | `vref_manual_overrides.yaml:562,989`, `decoder.py:407–409`. `SHHFN14408U006350` gives EURO_5. OPSI explicitly states EURO 4. | **Proven. Keep.** Variant-specific evidence is needed. Changing every R18A2 or EJ20 to a single different class repeats the original problem. |
| T-AUD-1209 | `decoder.py:419`, `has_egr` overrides. Honda, BMW and Subaru all gave MF-008 .90 on the documented five-gas sample. Replacing the decoded flag with false produced abstention and NOT_ASSESSED. | **UNPROVEN fitment. Keep.** Removing true or setting false globally would assert absence without evidence. NEEDS SOURCE. |
| T-AUD-1210 | `decoder.py:693`, override EJ20 `has_turbo: false`. STi and Passat both decoded naturally aspirated. The recorded HC 550 sample abstained. Forced turbo produced MW-009 1.00 on both. | **UNPROVEN fitment for the precise mappings. Keep.** A nullable induction state requires consumer work. NEEDS SOURCE. |
| T-AUD-1212 | `vds_engine_map.csv:2268,2329`. Berlingo MFLFX states six cylinders and I4. Saxo CDZ decodes three while the reference states four. The reference window excludes the incorrectly decoded years. | **Proven. Keep.** G3 removes the demonstrated false year and resulting display, but the contradictory map data remains. |
| T-AUD-1213 | `engine_ref.co_high_idle`. B48B20 149, D16Y8 190, EA825 231, EA888 Gen2 199, SkyActiv G 135. | **Proven. Keep.** Percent volume cannot exceed 100. Remove contaminated source data in the builder. The proposed 15% validation ceiling is NEEDS SOURCE. |

### Earlier audit topics and historical markers

| Source | Evidence or reason | Disposition |
|---|---|---|
| Opus V12 / Astra V11 | Upstream O₂ assignment for 5FR, EJ20 and R18A2 | UNPROVEN, NEEDS SOURCE |
| Opus V6 | `JF1SG5LW46G123456` gives one bank, `JF1GG9LK43G123456` gives two | UNPROVEN, NEEDS SOURCE |
| Opus V13 / Astra V12 | Rear O₂ presence from 1996 | UNPROVEN removal, retain earlier DROP |
| Opus V14 / Astra V10 | `1C3H8B3RX6Y149967` accepts X, 0 and Z. Incorrect 1 raises. | UNPROVEN removal, retain T-AUD-705 ruling |
| Astra V09 | I/O/Q pre-cleaning disclosure | UNPROVEN harm, retain DROP |
| Astra V15 | EURO_6 fallback caption | UNPROVEN removal, retain DROP |
| Opus V15 | Diesel mapping | Outside petrol scope |
| Opus V16 | The swapped VIN still produces a structurally valid HIGH 2004 result | UNPROVEN correction, retain DROP |
| T-AUD-213 | `cylinder_heuristic.py:345`, PSA ES9/ESX before overlapping I4 patterns | UNPROVEN removal, preserve |
| T-AUD-214 | `cylinder_heuristic.py:139`, BMW numeric-code rule | UNPROVEN removal, preserve |
| T-AUD-257 | `decoder.py:47`, basic-mode scope | Standing operator policy, preserve |
| T-AUD-415 | `cylinder_heuristic.py:52,253`, displacement and VW majority rules | UNPROVEN removal, preserve |
| T-AUD-704 | `switches.py:27`, PFI sensor defaults | Direct helper consumer and regression tests remain |
| T-AUD-732 | `tecdoc_ktype_bridge.py:235`, parameterised queries | Preserve |
| T-AUD-773 | `models.py:119,122,170`, missing downstream-trim references | UNPROVEN removal, NEEDS SOURCE |
| T-AUD-858 | `decoder.py:610,728`, unknown-year guard and era fallback | Preserve guard. G3 reconciles the stale documentation |
| T-AUD-1034 | `decoder.py:627`, weak-map row dropped before fuel refusal | UNPROVEN removal, preserve |

### Cross-lab ledger references

| Row | Why separate | Disposition |
|---|---|---|
| T-AUD-1219 | DNALab/GASLab treats a certificate CO value as a diagnostic window | UNPROVEN VINLab removal, keep with downstream owner |
| T-AUD-1221 | `composition.py:586` supplies four cylinders to the kinetic power-loss calculation when count is unknown | UNPROVEN VINLab removal, keep with analytics owner |
| T-AUD-1222 | COMLab `VehicleDNA` compatibility path differs from the wired metadata path | UNPROVEN VINLab removal, keep with DNALab/COMLab |

Other grep hits use a VIN as a test condition or propose a corpus runner. They do not identify an additional VINLab decision. They were excluded from the denominator.

## Ledger lines

One proposed line per accepted group. Diff references are inline in this report.

| Proposed title | Members closed | Diff | Pass line |
|---|---|---|---|
| Honour selected DNA mode and suppress unresolved engine specifications | T-AUD-1204, 1205 | G1 | Unticked HIGH matches no-VIN, 6,700 rpm accepted, no invented green specifications |
| Remove contaminated GD706, ACB6K and placeholder WMI associations | T-AUD-1214, 1215, 1216 | G2 | Three COMLab displacement fields unknown, generic diagnosis retained |
| Route unresolved year cycles and non-year WMIs to basic mode | T-AUD-1203, 1207, 1211 | G3 | Known wrong-era probes resolved, supported 5FR and 1991 Golf retained, 17/0 corpus moves, zero new FH |
| Downgrade unconfirmed air-metering equipment | T-AUD-1217 | G4 | Honda and BMW PARTIAL, confirmed Citroën and Subaru remain HIGH |
| Consolidate full-VDS and position-8 ambiguity checking | Astra V02, historical simplification | G5 | 12,987 identical lookup results, alternate fallback retained, CC 14 → 10 |
| Send the no-catalyst declaration in every input mode | T-AUD-1208 | G6 | Both basic-mode samples reach override consumer, CF-004 and RM-005 removed when checked |

## Not covered

- **Lab pytest — NOT RUN**, as instructed. Before/after pass and failure counts are **ABSENT**. No assertion is made about regression-test compatibility.
- The existing `test_type_code_year.py:62` expects a VF1 example to resolve to 2002. G3 changes that behaviour and requires explicit review of the test's premise.
- The UI proof executed the actual relevant form fragment with mocked Streamlit controls, followed by real widget validation, payload construction and wired diagnosis. A complete Streamlit `AppTest` session was not run.
- The v7 corpus uses its own raw-input conversion, bypassing UI payload creation. G1 and G6 therefore depend on their separate member probes for UI coverage.
- Full coverage used the Citroën VIN specified by the current `v7_impact.py`. The BMW full-mode variant is excluded by that runner.
- No external reviewer or live-web research was used. Outstanding physical equipment assignments remain NEEDS SOURCE.
- G3 uses an in-window engine reference as corroboration. It cannot independently establish a vehicle's model year when the engine association itself is wrong.
- No files, scratch exports, JSON results, commits or ledger changes were created.

## Count

| Population | Count |
|---|---:|
| Open VIN rows | 15 |
| Additional audit topics, including V02 | 9 |
| Distinct historical patch rows | 9 |
| Relevant cross-lab rows | 3 |
| **Census** | **36** |
| Grouped | 11 |
| Proven, ungrouped | 3 |
| Unproven for removal or outside scope | 22 |

**Census 36 = grouped 11 + ungrouped proven 3 + unproven 22.**

**Groups 6 = ACCEPT 6 + REJECTED 0.**

Final repository check:

```text
audit-T-AUD-fixes-20261211
8f9e66cfe1e6286e5be983554b961acf05d9e640
## audit-T-AUD-fixes-20261211...origin/audit-T-AUD-fixes-20261211 [ahead 1]
```

HEAD and working-tree status match the baseline.

SIMPLIFY: DONE